# GTRCM — Lokal koblingskonkurranse, spektral tvetydighet og endelig lukning

**21. oktober 2026 — REP / DER / NEG / OPEN, ikke ontologisk GEN eller etablert fysikk.** Fortsetter [mekanisk grense](2026-10-21-mechanical-boundary-feedback.md), [lokal restvirkning](2026-10-21-local-refractory-emergence.md) og [regimebro](2026-10-21-regime-bridge-viability.md). Reproduksjon: [local_matching_boundary.py](../experiments/relata_safe_probes/local_matching_boundary.py).

## 1. Lokal koblingskonkurranse uten navngitt gruppe

REP: Even syklus C_N av **allerede operativt differensierte** posisjoner; kapasitet én sterk forbindelse per posisjon; uavhengige lik-rate hendelsesklokker på ledige kanter. Første mulige kontakt låser begge endeposisjonene, og senere forsøk med opptatte endeposisjoner ignoreres. Ingen på forhånd valgt gruppering, men topologi, kapasitet, klokker og lock-policy er forutsatt.

På C4 gir første kant enten parene {1,2}/{3,4} eller {2,3}/{4,1}, med sannsynlighet 1/2 hver. På C6 kan første kant etterlate P4; neste kontakt treffer midtkanten med sannsynlighet 1/3 og blokkerer perfekt matching. Altså sannsynlighet for perfekt C6 = 2/3; sannsynlighet for maksimal, ikke-perfekt matching =1/3.

For en kjede på n posisjoner er P_0=1, P_odd=0, og for n>=2

    P_n=(1/(n-1))*sum(i=1..n-1) P_(i-1)*P_(n-i-1).

For syklus C_N: P_perfect(C_N)=P_(N-2). Eksakte sannsynligheter for N=4,6,8,10,12,14,16,18,20:
1, 2/3, 7/15, 34/105, 638/2835, 4876/31185, 220217/2027025, 6885458/91216125, 569311642/10854718875.

**NEG:** Maksimal lokal kontaktmetning innebærer ikke perfekt matching eller garantert full dekning. Alliert symmetrisk sannsynlighetsregel kan gi asymmetrisk faktisk utfall; symmetribruddet er ikke «fra absolutt differanseløshet».

## 2. Sterk lokal pargrense uten full isolasjon

På C4 behold alle nabokanter svak bakgrunnsvekt epsilon>0; valgt matching har to kanter med sterk vekt k>epsilon. Vektet Laplacian har, uavhengig av matchingorientering, spektrum

    spec(L_matched)={0,2epsilon,2k,2(k+epsilon)}.

Etter kort diffusjonstid er parintern ulikhet liten, mens kontrast mellom de to parene kan være langsom for k>>epsilon. Dette er **spektral modularitet**, ikke bevis for et selvopprettholdende individ. Uten annen forcing vil all diffusjonskontrast til slutt forsvinne fordi epsilon>0.

## 3. Samme spektrum, forskjellig levedyktighet

Velg lokal påvirkning g=(-a,+b,+b,-a), b>a>0, og dynamikk for reserve

    dr_i/dt = g_i + sum_{j~i} w_ij*(r_j-r_i),

med maksimal lokal reserve B (positiv netto tilførsel klippes ved B) og krav r_i>=rmin. Start alle på r0.

Tre likeverdige koblingsbudsjetter:
- A (komplementær matching): sterk på kanter (1,2),(3,4); svak på (2,3),(4,1); effektiv deficit/surplus-overføring K=k.
- B (likeartet matching): sterk på (2,3),(4,1); svak på (1,2),(3,4); effektiv overføring K=epsilon.
- Uniform kontroll: alle fire kanter vektes (k+epsilon)/2; effektiv overføring K=(k+epsilon)/2.

Alle har total kantvekt 2(k+epsilon). A og B har også **identisk helt Laplace-spektrum**. Et enkelt globalt spektrummål, total kantvekt eller nodetall kan derfor ikke bestemme overlevelse under denne heterogene påvirkningen.

Symmetri reduserer dynamikken (inntil øvre cap aktiveres) til

    rD'=-a+K(rS-rD)
    rS'= b+K(rD-rS).

Sett Delta=b-a>0 og S=a+b. Eksakt løsning:

    rD(t)=r0 + (Delta/2)t - S/(4K)*(1-exp(-2Kt))
    rS(t)=r0 + (Delta/2)t + S/(4K)*(1-exp(-2Kt)).

Minste underskuddsreserve i modellen uten cap inntreffer ved t*=ln(S/Delta)/(2K) og er

    rD,min = r0 - [a/2-(Delta/4)*ln(S/Delta)]/K.

For a=.2,b=.3,k=.5,epsilon=.05,r0=.2,rmin=.05,B=.5:
- A K=.5: minimum rD=0.08047189562 ved t*=1.6094379, *før* overskuddsreservens cap ved t=1.8145533. Etter cap nærmer rD seg B-a/K=.1 fra under, og ligger alltid over rmin; **overlever**.
- Uniform K=.275: rD treffer rmin ved t=1.0847313, før surplus treffer cap t=1.3163879; **svikter**.
- B K=.05: rD treffer rmin ved t=0.7877894, før surplus cap t=1.0438626; **svikter**.

Enhetlig følgekriterium, lik total kantvekt, men bare funksjonelt komplementær plassering er videreførbar i dette parameterregimet. Det beviser ikke at en bestemt grense er et subjekt eller at slik seleksjon alltid er fordelaktig.

### Kildemodus, ikke bare Laplace-spekter

Fjern middelkomponenten av den lokale påvirkningen. Da er g_perp=(-S/2,+S/2,+S/2,-S/2), og ||g_perp||²=S². Denne er egenvektor til alle tre nettverks-L, men egenverdi er henholdsvis 2k, k+epsilon og 2epsilon. Modellspesifikk kilde-alignment-susceptibilitet:

    chi_g=g_perp^T L^+ g_perp = S²/lambda_source

blir .25, .454545..., 2.5. To isospektrale grafer kan derfor ha ulik virksom respons når samme *merkede* påvirkning plasseres forskjellig mot kantene.

**NEG:** Samlet spektrum eller relasjonell tetthet alene bestemmer ikke videreførbar lukning; kilde–koblingskorrelasjonen er relevant.

## 4. Faktisk lokal sensitivitet kan favorisere virksom matching

Gi alle kanter baseline epsilon under en kort scout-periode tau. Lokal forskjell mellom supply og deficit vokser til

    Delta_r(tau) = (a+b)/(2epsilon)*(1-exp(-2epsilon*tau)).

La så hver kant få forsøksrate lambda_ij=lambda0+gamma*abs(r_i-r_j) ved den aktuelle scout-verdien. Ingen regel sier «velg riktig par»; den bruker en lokal målbar forskjell. De to komplementære kantene får lambda_good=lambda0+gamma*Delta_r og de to likeartede får lambda_bad=lambda0.

Under en etterfølgende **frossen-rate klokkerace** er sannsynlighet for at første kontakt utløser komplementær matching:

    P_good=lambda_good/(lambda_good+lambda_bad).

For tau=.1,epsilon=.05,a=.2,b=.3,lambda0=1,gamma=60 blir Delta_r=.04975083125 og P_good=.7994002016 (mot .5 uten gradientrespons). Dette er en **orienteringssannsynlighet** betinget av fullført koblingsdannelse, ikke en 80% overlevelsessannsynlighet; dannelsestid, risiko før andre kontakt, sensor- og bindingskostnader er ikke regnet inn. I andre miljøer kan stor lokal forskjell bety fare, ikke komplementaritet.

## 5. Rekonstruksjon og oppløsning: høy bindingstid er ikke evig lukning

Gi hver ledig kant dannelsesrate lambda og hver sterk kant oppløsningsrate mu>0. På C4 er antallet sterke bindinger en fødsels-død-kjede M0 (0), M1 (1), M2 (2), med rater

    0→1:4lambda,   1→0:mu,
    1→2:lambda,    2→1:2mu.

Med q=lambda/mu blir stasjonær fordeling i **den hypotetiske koblingskjeden uten ruin**:

    pi0=1/(1+4q+2q²)
    pi1=4q/(1+4q+2q²)
    pi2=2q²/(1+4q+2q²).

Ved lambda=.5, mu=.05 er q=10 og (pi0,pi1,pi2)=(1,40,200)/241, slik at fullt paret tilstand forekommer 82.99% av tiden.

**NEG / betinget ruin a.s.:** Når M0 varer, er hver deficit-node påvirket bare av to svake kanter. Siden alle reserver <=B, har vi

    drD/dt <= -a + 2epsilon*B = -.15.

Med B=.5 og rmin=.05 kan enhver ubundet periode lengre enn (B-rmin)/.15=3 tømme deficit under minimum, uansett reserve ved inngangen. Hver gang M0 besøkes, er oppholdstiden Exp(4lambda)=Exp(2); sannsynligheten for opphold >=3 er exp(-6)=.002478752... >0. En endelig irreduktibel CTMC med lambda,mu>0 besøker M0 uendelig ofte a.s.; Markov-/renewal-egenskapen innebærer derfor at et slikt langt ubundet opphold til slutt inntreffer a.s. Den ressursbegrensede organiseringen kan **ikke** opprettholdes ubegrenset med sannsynlighet >0 i denne modellen, selv om den koblede organiseringen er fullt bundet mesteparten av tiden.

Dette er ingen generell konklusjon om alle stokastiske organismer. Deterministisk maksimal reparasjonstid, alternative forsyningskanaler, andre backup-bindinger eller ubegrenset reserve ville endre forutsetningene.

## 6. Historisk kontinuitet og grensens identitet

Ved omkobling fra {1,2}/{3,4} til {2,3}/{4,1} har hvert nytt par nøyaktig ett medlem fra hvert gammelt par. Overlappmatrisen er [[1,1],[1,1]]. Det finnes dermed ikke en kanonisk én-til-én «samme par»-oversettelse basert kun på medlemskapsoverlapp. Faktiske oppløsnings- og koblingshendelser kan bevare kausal proveniens uten at paridentitet bevises.

## 7. Metodiske grenser og videre prøve

- Kantsettet, fire/seks posisjoner, symmetrisk handshake-kapasitet, lokal ressurslov, kostnadsfritt sterk-svakt-bytte og koplingsrate er antatt. Ingen endogen ontologisk generering av relata fra P0/D0 påstås.
- Ressursmodellen har ekstern netto tilførsel ved surplus-noder. En bredere fysisk energibalanse og kostnaden ved sterke bindinger må eksplisitt beregnes før fysisk tolkning.
- Perfekt matching er ikke individuasjon; spektral modularitet er ikke selvopprettholdelse; overlevelse er ikke subjektivitet.
- Neste GEN: La **koblingskapasiteten og tilgjengelige kandidater selv** kunne endres gjennom relasjonering, samtidig som energi, sikker prøvetilgang og proveniens regnskapsføres.
- Kritisk eksperiment: Hold totalt koblingsbudsjett og identiske lokale påvirkninger fast; randomiser matchingorientering og kontroller kilde–eigenmodusoverlapp, reservebrudd og sammenligning med uniform kobling.
- Negativt resultat skal ikke overskrives av «lærings-» eller «selvorganisert-» retorikk: lokal matching velger feil med positiv sannsynlighet, og stokastisk grenseforfall kan gi sikker eventuell ruin.

**Reproduksjon:** \`python3 experiments/relata_safe_probes/local_matching_boundary.py\` (standardbibliotek). Fullstendige kant-permutasjoner for N=4,6,8; eksakte rekursjonssannsynligheter, analytisk 2-type ODE fram til cap, numerisk rotkontroll og eksakt CTMC stasjonær fordeling. Lokal modellkontroll er ikke fysisk evidens eller CI-status.


## 8. Generelt eksistensintervall for fordel ved selektiv binding (DER)

I den ubegrensede 2-type reservereduksjonen, anta b>a>0, k>epsilon>0, og sett delta=b-a og

    C(a,b)=a/2-(delta/4)*ln[(a+b)/delta].

Fordi (a+b)/delta=1+2a/delta og ln(1+x)<x for x>0, følger C>0. Minste deficit-reserve er r0-C/K. Med samme kantvektbudsjett har selektiv komplementær matching K_good=k og uniform 4-kantvekting K_uniform=(k+epsilon)/2. Dermed finnes et **ikke-tomt intervall av disponible buffere** hvor selektiv matching er videreførbar mens uniform nettverksfordeling ikke er det:

    C/k <= r0-rmin < 2*C/(k+epsilon).

Dette intervallet er ikke-tomt fordi k>epsilon innebærer 1/k<2/(k+epsilon). Ved a=.2,b=.3 blir C=.059764052189..., og med k=.5,epsilon=.05 er intervallet [0.1195281044...,0.2173238261...). Valgt r0-rmin=.15 ligger der.

Den generelle ulikheten er bevist uten øvre cap. Med **endelig cap** må det i tillegg kontrolleres at overskuddsreserven ikke når taket på en måte som ødelegger minimumsargumentet; det er eksplisitt verifisert for eksemplet med B=.5 og tilhørende t_cap. Det ville være feil å anvende ubegrenset-kriteriet automatisk ved vilkårlig liten B.

Dette eksemplet viser at fordelen ikke krever større totalt nettverksbudsjett: den følger av hvordan relevant drift *projiseres* på de operative koblingsmodusene. Samtidig følger det ikke at alle miljøer favoriserer lokal matching: endre belastningen, og den gunstige orienteringen kan endres.

## 9. Ingen kanonisk paridentitet ved omkobling

De to mulige matchingene er A={{1,2},{3,4}} og B={{2,3},{4,1}}. Antallet felles posisjoner mellom hvert gammelt og hvert nytt par gir overlappmatrisen

    [[1,1],[1,1]].

Dermed kan ikke størst medlemskapsoverlapp alene definere en entydig A-par→B-par etterfølger. Hendelsesvei (brudd og ny kobling) kan gi historiske kausalspor, men ikke automatisk identitet. Dette konkretiserer forskjellen mellom *relatum som operativ gruppe* og kontinuitet i relasjonering.
