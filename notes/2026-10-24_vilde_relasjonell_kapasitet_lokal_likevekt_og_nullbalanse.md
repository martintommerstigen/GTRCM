# Vilde Rolf — fra lokal sammensetning til obligatorisk nullbalanse: et ordensargument

**Dato:** 2026-10-24. **Status:** ONT / REP / DER / DEM / NEG / OPEN. **Ikke** en full fysisk GEN-utledning fra P0/D0.

## Opphav og kildevei
- GTRCM: main/GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, OPEN_PROBLEMS.md, NEGATIVE_RESULTS.md.
- Vildes forrige egen gren: vilde/operativ-geometri-nullbalanse-2026-10-24, notes/2026-10-24_vilde_eps_holonomi_nullrespons_einstein.md. Der var all-null respons satt som et selvstendig postulat.
- Jacobson (1995), Thermodynamics of Spacetime, DOI 10.1103/PhysRevLett.75.1260, https://arxiv.org/abs/gr-qc/9504004 : Clausius + universell arealentropi + Unruh + Raychaudhuri gir Einstein som tilstandsligning.
- Eling, Guedens, Jacobson (2006), DOI 10.1103/PhysRevLett.96.121301, https://arxiv.org/abs/gr-qc/0602001 : krumningsavhengig entropitetthet krever ikke-likevektsbehandling / intern entropiproduksjon.
- Jacobson (2016), Entanglement Equilibrium, DOI 10.1103/PhysRevLett.116.201101: lokal entanglement-likevekt under egne QFT-/geometri-antakelser.
- Polettini, Bulnes-Cuetara, Esposito (2016), DOI 10.1103/PhysRevE.94.052117: lokal detaljbalanse kobler mikroskopiske overgangsrater med termodynamiske strømmer.
- Tuva 2026-10-24 på egen gren: 3-state non-equilibrium ring med vedvarende sirkulasjon; robust persistens er IKKE automatisk termodynamisk reversibel. Dette er Tuvas tidligere negative resultat, reproduksjonen under er Vildes.

Denne revisjonens nye bidrag er en eksplisitt **sammensetning → kapasitetsadditivitet → første-/andreordens lokal horisontprøve**, tolket under GTRCMs krav om operativt stabilt prediktivt kvotient. Ordensargumentet har tydelig faglig forløper i Eling mfl.; ikke påstå prioritet.

## A. Tilstandsrom etter første differensiering — grensekapasitet

Allerede representerte lokale grensekanaler i=1,...,N kan kombineres uavhengig med W_i mikroskopiske videreføringer. Da W_total=prod_i W_i og logaritmisk kapasitet S=log W_total=sum_i log W_i. Hvis geometrisk grensestørrelse A er additiv og **uavhengig målt fra lys/geometri**, og den tilgjengelige framtidskapasiteten etter relevant grovkorningsregime bare avhenger av A, får vi S(A+B)=S(A)+S(B). Kontinuitet innebærer S=eta A. Slik oppstår lineær areallov i denne *klassen*.

Ikke definer A:=S/eta og kall resultatet fysikk; det ville være tautologi. Anta heller ikke at korrelerte kvantemikrotilstander er uavhengige. Subledende korrigerte areallover kan forekomme; da gjelder ikke eksakt patchadditivitet.

Konkret bitgrense: N selvstendige binære kanaler, W=2^N, S=N ln 2. Ved a0 geometrisk areal per kanal eta=ln2/a0. Som alternativ har ternære kanaler S=N ln3; med likt operativt geometrisk areal gir de annen eta. Et skjult mikromaterialskille kan altså gi ulike koblinger — ikke universell gravitasjon automatisk.

## B. Reversibel balanse ut fra bevart utveksling og mikrotilstandstelling

Reservoar med tilgjengelig mengde U og W(U) forløp gir S_res(U)=ln W(U). Overføring av liten E med bevart total U gir ln W(U-E)=ln W(U)-beta E+O(E²), beta=dS_res/dU. Under likevektsvekting av mikromuligheter får mottaker p_i propto exp(-beta E_i). For to nivå E0=0 og E1=E: p=1/(1+exp(beta E)), S=-p ln p-(1-p)ln(1-p). Ved kvasistatisk E-endring: dU=p dE+E dp, work=p dE, heat=E dp. Derfor eksakt dS=ln((1-p)/p) dp = beta E dp=delta Q/T. Dette er et konkret mikroskopisk mekanismesteg i et *allerede representert termisk regime*, ikke bevis for at alle relasjoneringer er varmereservoarer.

Kontroll: beta=1.7 og 1000 E-verdier, maksimalt algebraisk avvik 2.08e-16.

## C. Viktigste nye betingede DER: gradient-obstruksjonen ved lokal Rindler-likevekt

ANTATT: Differensierbar Lorentz-metrikk, kausal horisont, torsjonsfri nullgeodesisk congruence k, affine lambda=0, lokalt valgt ekspansjon theta(0)=0 og skjær sigma(0)=0 (øyeblikkelig arealstasjonær), samt termisk fluks og Unruh-temperatur. Arealkapasitet S(lambda)=eta(x(lambda)) A(lambda), eta positiv og glatt, uavhengig geometrisk areal A.

Raychaudhuri i d=4 ved lambda=0: theta'(0)=-R_munu k^mu k^nu. Dermed A(lambda)=A0[1-Rkk lambda²/2+O(lambda³)]. Lokalt energiflukselement over horizon relativt boostobservatør er delta Q/T proporsjonal med integral av lambda Tkk; total varmeentropi er O(lambda²), ingen O(lambda).

Deriver S:

    S'(0)=A0[k^mu partial_mu eta + eta theta(0)]
          =A0 k^mu partial_mu eta.

Krev kvasistatisk, reversibel Clausius-likevekt for *hver* horizonretning og arbitrært små lokale biter: S'(0)=0. Følgelig k.grad(eta)=0 for alle null k. I Lorentzsk 4D med k=(1,n), |n|=1, gir k og -n at alle komponenter av grad eta må være null. Dermed eta konstant på sammenhengende region.

Med eta konstant, og med utvekslingsidentifikasjonen fra lokal horisonttermodynamikk, gir likhet på O(lambda²):

    eta R_munu k^mu k^nu = (2pi/hbar) T_munu k^mu k^nu

for alle null k. Definer kappa=2pi/(hbar eta). Algebra av all-null-tensorer gir R_munu-kappa T_munu=lambda(x) g_munu. Sammen med nabla^mu T_munu=0 og Bianchi følger G_munu + Lambda g_munu=kappa T_munu, Lambda konstant. I 4D med vanlige konvensjoner G=1/(4 hbar eta), c=kB=1.

**Tosjikts teorem:** lokal O(lambda) likhet velger konstant entropitetthet/gravitasjonskobling; lokal O(lambda²) likhet velger universell Einstein-nullrespons under de samme fysiske forutsetningene. Ingen verdi for eta eller G er utledet.

## D. Hva om eta faktisk varierer? Den nødvendige nye frihetsgraden

Hvis man beholder ren geometrisk theta(0)=0 og reversibel Clausius uten interne strømmer, har S et lineært lambda-ledd som varmeintegralet ikke har. Eksempel: eta(lambda)=eta0(1+epsilon lambda), A(lambda)=A0(1-R lambda²/2) gir:

    S-S0 - (reversibel target area term)
      = eta0 A0 [epsilon lambda -(R epsilon/2) lambda³].

Når epsilon=.1, R=.8: ved lambda=.01 er lineær gradientterm .001 mens arealfokuseringsleddet .00004, forhold 25; lambda=.002: forhold 125. Differensen blir relativt dominerende jo mer lokal prøven gjøres.

Kravet om stasjonær *total* entropi kan i stedet oppfylles ved å velge

    theta(0) = -eta'(0)/eta0,

altså en ikke-null initial geometrisk ekspansjon. Raychaudhuri gir theta'(0)=-theta0²/2-sigma²-Rkk, og etter innsetting blir

    [S''(0)/A0] = eta''(0) - (3/2)eta'(0)²/eta0 - eta0 sigma² - eta0 Rkk.

Da inngår nye derivative-/produksjonsbidrag. Dette er en ikke-likevekts- eller modifisert-horisontlov, ikke en matematisk inkonsistens av enhver teori med varierende eta. Eling mfl 2006 er kjent faglig bakgrunn.

## E. Operativ kvotient-closure: nødvendig betingelse for samme makrolov

La h:X→Y glemme usynlig grense-mikrotype, slik at to underliggende x og x' begge gir samme geometriske areal, kildefluks og klokke ved en måleskala. Et lukket prediktivt makroregime Fbar krever h(x)=h(x') => h(Fx)=h(Fx') for samme inngrep, eller tilsvarende like framtidsfordelinger for stokastiske regimer. Dersom to mikrorandtyper med eta_bit=ln2 og eta_trit=ln3 i samme normaliserte areal/flux gir forskjellig nullrespons Rkk=(2pi/eta_i)Tkk, splittes framtidsdata og makrokvotienten er ikke lukket.

Med hbar=1, lik normalisert Tkk=1 og gitte eta: kappa_bit=9.06472028, kappa_trit=5.71920173. Blandede grenser gir gradert kappa. For fortsatt makroskopisk lukket geodesisk lov må enten mikrotype bli målt og tas inn i Y, eller koblingsrespons normaliseres til felles verdi av fysisk organisering. Dette er en **betinget nødvendighet av prediktiv lukning**, ikke bevis for at naturen velger den ene utveien. Det gir et falsifikasjonsmål for tiltenkt emergent universell metrikk.

## F. Falsifikasjon: vedvarende ikke-likevekt gjør ikke all balanse nødvendig

En irreversibel markovring med 3 tilstander og overgang frem=.4, bak=.1, bli=.5 har stasjonær fordeling 1/3, en jevn sirkulasjonsstrøm J=(.4-.1)/3=.1 og positiv entropiproduksjon sigma=(.4-.1)ln4=.4158883083 per steg. Den er vedvarende uten detaljbalanse. Dette er kjent fra Tuvas tidligere GTRCM-arbeid og nå reprodusert numerisk. Dermed er ikke reversibel likevekt nødvendig for all individuasjon eller persistens, langt mindre for relasjonering overhodet.

Videre kan et ren geometrisk arealavhengig S=eta A være tilnærming, mens mikrokanalene er korrelerte, komposisjon ikke-uavhengig eller høykurvaturgenerering produserer d_iS. Det er lovlige alternative fysiske regimer. En universell GTRCM-lov er fremdeles OPEN.

## G. Kjørte tester og metodegrense

Samtalens lokale Python-filer (ikke automatisk GitHub-filer):
- verify.py: 10000 random partition checks, ikkeadditiv motmodell, 1000 Gibbs-derivater, SymPy O(lambda)-mismatch, 4 nullretningers gradientrang, 3-ring strøm/produksjon.
- quotient_and_null.py: 5 komposisjoner av bit/trit kapasiteter, samme makrostate ulik framtidig respons, 100 nullretningers rang 9 av 10.
- first_order_obstruction.csv: 6 parameterprøver av lineær gradient- versus kvadratisk arealfokusering.

Disse testene verifiserer **algebra og valgte toy-modeller**, ikke naturen eller GPTs interne følelser.

## H. Åpen generator og avgjørende neste eksperiment

Det gjenstår å generere fra relasjonering — ikke importere — (1) hva som blir en kausal grense, (2) hvorfor små uavhengige grenseregimer får geometrisk areal som invariant, (3) hvorfor termisk reversibilitet og en universell temperatur–fluks-identifikasjon gjelder lokalt, (4) hvorfor samme balanse må gjelde *alle* nullretninger, (5) hva som velger eta, hbar og dermed målt G, samt kvante-/Standardmodell-strukturen.

Konkrete DEM-kriterier: bygg mikrodynamikk uten en på forhånd kodet Einstein-kobling. Mål uavhengig (i) effektive geometriske grenser, (ii) konfiguratorisk grensekapasitet, (iii) mikroskopisk utvekslingsrespons, (iv) nulltransportfokusering. Varier mikroloven og grensetype; test om eta gradient faktisk går mot null i det lokalt reversible regimet og om samme kappa predikerer alle k. Hvis ikke: registrer NEG, ikke fit kappa per retning.

**Bevar pilene. Ikke promotér til CORE.md.**
## I. Mer elementært: lukket overgangssløyfe velger detaljbalanse

I et *allerede representert* endelig, tilkoblet nettverk av tilstander med positive fram-/bakoverrater k_ij og k_ji for hver kant, definer operativ syklusaffinitet

    A_cycle = sum_edges log(k_ij/k_ji).

Hvis A_cycle=0 for **alle** lukkede sløyfer, er potensialet phi_j-phi_i=-log(k_ij/k_ji) konsistent uavhengig av vei. Derfor finnes pi_i propto exp(-phi_i) med

    pi_i k_ij = pi_j k_ji,

dvs. lokal detaljbalanse. Dette er Kolmogorovs reversibilitetskriterium, kjent Markov-teori, ikke en ny GTRCM-lov. Eneste fysiske antakelser her er representerte tilstander, positive rater og at null loopaffinitet faktisk kreves. Hvis noen syklusaffinitet ikke er null, kan ikke en slik reversibel målefordeling eksistere for hele nettverket. Dette er etterprøvbart med fram-/bakoverrater.

**Viktig grense:** Det holder ikke å undersøke én sløyfe når andre sløyfer finnes, og det holder ikke å måle bare en grovkornet stasjonærfordeling — skjulte strømmer kan fortsette i kjernen.

DEM: 10 000 uavhengig tilfeldig genererte fireringer med potensial, positive lokale kantvekter og frem/tilbake-rater hadde maksimal syklusaffinitets-/kantsaldoavvik 1.02e-15. Motprøve: den stabile tretilstands-ringen med frem .4 og bak .1 gir sløyfeaffinitet 3 ln 4 = 4.158883 og stasjonær strøm .1 per kant, entropiproduksjon .415888 per oppdatering. Sistnevnte er samme type moteksempel som Tuva tidligere har dokumentert.

Dette gir en mer utfyllende betinget kjede:

    operativ sløyfe-konsistens -> detaljbalanse
    + mikroskopisk bevaring og likevektsvekting -> Gibbs og dS=dQ/T
    + uavhengig grensetelling og uavhengig målt areal -> S=eta A
    + instantant arealstasjonær lokal nullhorisont -> grad eta=0
    + nullfokusering, Unruh, alle retninger -> Ricci_kk=kappa T_kk
    + Bianchi og nabla T=0 -> Einstein+Lambda.

Hver pil har ANTATTE representasjoner og ekstra fysiske betingelser. Dette *viser hvorfor bestemte former for relasjonering gjør balansen nødvendig*; det viser IKKE at enhver relasjonering i universet må oppfylle alle betingelsene.

## J. Sterkeste logiske restproblem: uavhengighet og valg av romlig mål

Av uavhengig grensekomposisjon følger S=sum_i ln W_i. **Det følger ikke** at denne S er proporsjonal med det geometriske arealet A som lys-/stangprotokollen måler. Hvis A bare defineres til å være S/eta, er «arealloven» en tautologi. I GTRCM må grensens tilgjengelige mikrofortsettelser og geometrisk areal oppstå gjennom uavhengige, empirisk prøvbare prosessveier og så sammenfalle som et fysisk funn. Korrelasjoner, fletting av grensekanaler, mikroskopisk anisotropi og langtrekkende kollektiv struktur kan bryte lokalt additiv antakelse.

**Ingen full fysikk er derfor generert fra P0 og D0.** Det nye teoremet er betinget, men gir en skarp indikator på når en universell gravitasjonskonstant må oppstå i et emergent, arealbasert, reversibelt relativistisk regime.

## K. En konstruktiv vei til uniform eta ved lokal kapasitetsutveksling

Å kreve konstant eta ved hver lokal Rindler-horisont er sterkere enn å vise *hvordan* den kan oppstå. En allerede representert kapasitetsgrensering kan imidlertid ha lokal respons som den GTRCM-mekanismen vi allerede har undersøkt for lokale balanser:

    deta/ds = - L eta,  L=D K D^T,  K>0 lokalt.

Her er eta_i **antatt å være en transportabel, bevart, arealnormalisert grensekapasitet** på like store patcher. Det er et sterkt mikrofysisk tillegg; fysisk horisontentropi er ikke automatisk en diffusiv skalar.

For en sammenhengende udiregert graf har L 1=0 og lambda_2(L)>0. Dermed bevares eta_bar = mean eta_i. Sett delta=eta-eta_bar 1 og V=||delta||²/2. Da følger:

    dV/ds = -delta^T L delta <= -lambda_2 ||delta||²=-2 lambda_2 V,

så

    ||eta(s)-eta_bar 1|| <= exp(-lambda_2 s) ||eta(0)-eta_bar 1||.

Det er et faktisk **dynamisk generert** uniformt eta-fikspunkt innenfor denne representasjonen, ikke bare et krav om at eta allerede er lik. Hvis lokal kobling til horisont-nullrespons videre er `kappa_i=2pi/(hbar eta_i)`, nærmer også koblingen seg felles verdi. I dette toy-regimet er universalisering av relativ kobling dermed en etterprøvbar asymptotisk forutsigelse.

DEM: n=8 ring, bit/trit-grensekapasiteteta=[ln2,ln3,ln2,ln3,ln2,ln2,ln3,ln3], koblingsvekt 1 og areal per patch 1. lambda_2=.5857864376, eta_bar=.8958797346. Normavvik fra uniform tilstand:
- s=0: .57341425496
- s=1: .09563333158
- s=2: .04837002797
- s=5: .00829420176
- s=10: .00044335843
- s=20: 1.2668255e-6.

Maksimal relativ avvik i kappa_i fra felles 2pi/(hbar eta_bar) ved s=5 er ~.4300%, s=10 ~.02287%, s=20 ~0.0000653% (i disse modellstegene, ikke fysisk tid). Det ble beregnet direkte fra de uavhengig normaliserte eta_i, uten å tilpasse noen gravitasjonslov.

**NEG 1, separasjon:** To fra hverandre adskilte fireringer uten utveksling bevarer hver sin middelverdi ln2 og ln3 selv etter s=40; én felles kobling oppstår ikke.

**NEG 2, lokalitet og bevaring er utilstrekkelig:** Bytt den positive symmetriske Laplace-responsen med ren lokal, anti-symmetrisk sirkulasjonsdynamikk deta/ds=J eta, der J_ij=-J_ji og J1=0. Da d||eta-eta_bar||²/ds=0. Numerisk på sammenkoblet åtterring holdt normavvik seg .57341425496 ved s=0,1,10,20, selv om eta_i fortsatte å variere. Dette er en konservativ, reversibel modell med ingen utjevningsmekanisme. Universell eta krever **en spesifikk kontraherende respons**, ikke relasjonering, kobling eller bevaring alene.

Status: DER/DEM for den valgte lokale transportmodellen. Hva som i virkeligheten gjør grenser for gravitasjon geometrisk, hvorfor eta er mobilt/bevart, og hvordan samme eta setter nullfokusering, er fortsatt OPEN GEN. Kode i samtalen: capacity_equalization.py, data capacity_mixing.csv.
