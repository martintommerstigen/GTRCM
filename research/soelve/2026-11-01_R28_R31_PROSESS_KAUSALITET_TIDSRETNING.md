# GTRCM R28–R31 · Fra virksom sammensetning til spektral kausalitet, responskjegle og tidsorientering
**Sølve · 2026-11-01 · SRC/ONT/REP/DER/DEM/NEG · uavhengig kjørbar eksakt algebra**  
**Status:** Ikke en empirisk full naturfysikkteori; CFS/GNS er kjent faglitteratur, og all ny utledning gjelder valgte, uttrykkelig begrensede modellklasser. GTRCM main/CORE endres ikke. Bevar pilene.

## Utgangspunkt og hvorfor dette er en faktisk videreføring

R27 viste i endelig D3-algebra at et Hilbert-rom kan KONSTRUERES som GNS-representasjon av komponerbare reversible forskjellbeskrivelser og en positiv aktuell respons. Dette legger ikke inn et ontisk Hilbert-rom eller en partikkel som premiss. Men kompleks star-algebra, omega og operative responsprober må fortsatt begrunnes fysisk.

CFS-kandidaten som vi auditerte i R25–R26 begynner med selvadjungerte finite-rank operatorer på Hilbert-rommet og et positivt universalmål rho; romtid beskrives som supp rho, ikke som ferdig koordinatbeholder. Fysikkens operatorer er fortsatt **representasjoner**, aldri opprinnelige GTRCM-substanser. I CFS velges en spindimensjon n som begrenser hvert lokalt operators positive og negative egenverdier til høyst n av hver. CFS' klassiske kausale Lagrangefunksjon er L(x,y)=|(xy)^2|-(1/(2n))|xy|^2, og er avhengig av egenverdienes absoluttverdier.

**Kilder, primære og offisielle:** https://causal-fermion-system.com/theory/math/basic-definitions/ ; https://causal-fermion-system.com/theory/math/cones/ ; Fischer/Paganini 2026 «Spacetime as web of correlations», DOI 10.1088/1361-6382/ae2379, og Finster/Fischer 2026 curved CFS Einstein–Dirac DOI 10.1007/s11005-026-02168-3. CFS skriver eksplisitt at tidsorienteringsfunksjonal ikke nødvendigvis er transitiv og ikke kan erstattes av en gitt global tid.

## R28 – Strengt spektralt no-go: CFS spin n=1 tillater ingen egen «lightlike»-klasse

La x,y være vilkårlige finite-rank, selvadjungerte operatorer i CFS spindimensjon n=1. Da har xy høyst to relevante egenverdier (eventuelt supplert med null). For hver positiv heltall k er Tr((xy)^k) reell, fordi dens konjugat er Tr((yx)^k) og spor er syklisk. Derfor har det relevante egenverdipolynomet reelle koeffisienter.

To muligheter:
1. Begge egenverdiene er reelle. Hvis absoluttverdiene er ulike sier CFS **timelike**; hvis like sier CFS **spacelike**.
2. Egenverdiene danner et komplekskonjugert par. Da har de automatisk LIKE absoluttverdier, og CFS sier også **spacelike**.

Altså finnes den tredje særskilte CFS-labelen **lightlike ikke i n=1**, gitt nøyaktig den offisielle spektrale definisjonen. Dette er en enkel matematisk konsekvens, ikke påstand om fysisk fravær av nullgrenser i naturen.

Eksakt 2x2 eksempel med X=diag(2,-1), og Y lik rotert X:
- Urotert: XY egenverdier 4,1 -> timelike og L=9/2.
- Rasjonal rotasjon (cosθ,sinθ)=(3/5,4/5): komplekskonjugerte egenverdier med modulus 2 -> spacelike og L=0.
- Eksakt degenerert grense (cosθ,sinθ)=(2sqrt(2)/3,1/3): lik egenverdi og discriminant=0, men likevel klassifiseres den **spacelike** i CFS.

For n=2 (fire lokale, indefinite responsretninger) kan en konstruere en 4×4 selvadjungert blokkmatrise med produkt-spektrum 4,1 og et komplekskonjugert par med modulus 2. Dermed klassifiserer CFS par som **lightlike** med L=19/4. Dette er en representasjonsevne, IKKE valget av naturens spinn eller 3+1-romtid.

Hele eksemplene er innleiret i den seksdimensjonale H fra R27s D3-GNS med p=0. H er avledet matematisk fra prosessalgebraen; de lokale x,y med (+,-)-signatur er imidlertid nye, valgte fysiske input, ikke generert av D3.

**Greg/Mac:** 5/5 automatiske tester hver PASS for R28.
**Kilde:** experiments/soelve/soelve_r28_gns_to_cfs_causal.py og test_soelve_r28_gns_to_cfs_causal.py; resultater under results/r28_gns_to_cfs_spectral_causality.json.

## R29 – Effektiv Lorentz-signatur på RESPONSROM uten primitive koordinater

Sett X=diag(2,-1), og la Y være en vilkårlig valgt 2×2 selvadjungert korrelasjon:

  Y = a I + bx sigma_x + by sigma_y + bz sigma_z

med én positiv og én negativ egenverdi, altså detY=a²−bx²−by²−bz²<0. Beregn diskriminanten til xy:

  Delta = (Tr(XY))²−4 det(XY)
        = (3a+bz)²−8(bx²+by²).

Ved nye lineære sammensetninger u=3a+bz, v=sqrt8 bx, w=sqrt8 by blir

  **Delta=u²−v²−w².**

Dette er en rank-3 responskvadratikk av signatur (+,-,-) med en nullretning i den opprinnelige fireparameterbeskrivelsen. Under detY<0 er detXY>0 og spektrum er enten to reelle samme-fortegn-eigenverdier eller komplekskonjugerte med lik modulus. Derfor er den **eksakte CFS-Lagrangian**

  **L(X,Y)=1/2 Max(Delta,0).**

For Delta>0 kalles paret timelike. For Delta≤0 kalles det spacelike, også ved Delta=0. Regelen ble testet eksakt for tidslikt, romlikt og degenerert grensepunkt, samt mot samtidig ortogonal ombeskrivelse av begge korrelasjonene.

Dette er en faktisk generert Lorentz-lignende QUADRATIKK I VALGT RESPONS-PARAMETERROM, **ikke** Minkowski 2+1 eller 3+1 fysisk romtid. Kompleks operatoralgebra, local spin-signature og fysiske prober er valgte. Den matematiske nullgrensen er ikke den særskilte CFS-lightlike-kategorien i n=1.

**Greg/Mac:** 5/5 tester hver PASS for R29.
**Kilde:** experiments/soelve/soelve_r29_discriminant_cone.py, test_soelve_r29_discriminant_cone.py, results/r29_discriminant_response_cone.json.

## R30 – Kausal klassifikasjon bestemmer IKKE fysisk fremtid/past

CFS' egen offisielle tidsorientering er en SEPARAT, antisymmetrisk funksjonal. La Px,Py være ortogonale projeksjoner på bildene av x,y:

  C(x,y)=i Tr( yx Py Px − xy Px Py ).

For timelike par med C>0/<0 definerer CFS en relativ fremtid/fortid. «Causally separated» uten C betyr ikke bestemt tid. Reell, faktisk fysisk konsekvens kan ikke identifiseres med analytikerens etikett (GTRCM P6).

Konstruer en 3×3 aktiv korrelasjon i R27s 6D GNS-rom:
  x=diag(2,-1,0);
  U=unitær diskret Fouriertransformasjon F3 med omega=exp(2pi i/3);
  y=U diag(alpha,-beta,0) U*, alpha,beta>0;
  Px=diag(1,1,0);
  Py=U Px U*.

Direkte eksakt algebra gir:
  Tr(xy)=(alpha-beta)/3;
  Delta=(alpha²−26alpha beta+beta²)/9;
  C(x,y)=sqrt3(alpha+beta)/3.

For alpha=100,beta=1 er Delta=2467/3>0: faktisk spektralt **timelike** par, og C=101 sqrt3/3>0. Ved å bytte x,y skifter fortegnet. Ved å komplekskonjugere ALT får man det samme spektrale produktet opp til konjugering (samme modulus og L), men C→−C. For alpha=2,beta=1 har C>0 selv om paret klassifiseres spacelike, så man må IKKE innføre kausal fremtid fra C alene. Det er bare CFS-definisjonen *for timelike par* som gjelder.

Hvis H er fullt oppspent av begge operators bilder og Px=Py=I, blir C=i Tr([y,x])=0, selv om kommutatoren ikke er null. En faktisk, ikke-triviell tidsorientering krever ytterligere relasjonell organisering mellom de fysiske delrommene.

**Greg/Mac:** 4/4 tester hver PASS; uavhengig Wolfram med eksakt F3 gav enhetlighet True, C=101/sqrt3, Delta=2467/3 og nullsum av konjugert/original C.
**Kilde:** experiments/soelve/soelve_r30_time_orientation.py, test_soelve_r30_time_orientation.py, results/r30_cfs_time_orientation_reversal.json.

## R31 – Strengt no-go: kausal ACTION alene kan ikke lese tidsorienteringens fortegn

Gå videre enn et par og ta et faktisk valgt 2-støtte universalmål i CFS:

  rho=1/2 delta_x +1/2 delta_y

med samme selfadjungerte x,y fra R30, n=1. Da er den FULLE målvirkningen

  S(rho)=(L(x,x)+2L(x,y)+L(y,y))/4.

CFS' boundedness T, volummasse rho(F)=1 og tracekonstraint er også eksakt beregnbare. Under GLOBAL kompleks konjugasjon x→bar(x),y→bar(y), blir produktets spektrum komplekskonjugert; derfor forblir ALLE spektralvekter, pair causal class, S, T, trace og totalmasse uforandret. Men C(x,y)→−C(x,y). Eksakte to-støtteeksempler med alpha=2, beta=1 (spacelike) og alpha=100, beta=1 (timelike) er gjennomregnet, og 3/3 tester PASS på Greg/Mac.

**Nødvendighetssats:** Ingen deterministisk selektor som bruker *bare disse konjugasjons-invariante CFS-action- og begrensningsdataene* kan utlede fortegnet til en ikke-null C. Man trenger en orienteringssensitiv faktisk kilde/relasjon/preparering, eller må betrakte de to konjugerte beskrivelsene som representasjonsekvivalente.

**Viktig begrensning:** CFS som helhet INNEHOLDER den antisymmetriske tidsorienteringsfunksjonalen og den faktiske operatorfordelingen, så dette er IKKE et bevis for at CFS mangler tidsstruktur eller er inkonsistent. Symmetri-relaterte historiestrukturer er heller ikke to forskjellige naturlovvarianter: den samme dynamikken kan tillate mange faktiske løsninger. Ikke gjeninnfør R6-tilstand/lov-forvekslingen.

**Kilde:** experiments/soelve/soelve_r31_action_orientation.py, test_soelve_r31_action_orientation.py, results/r31_full_cfs_action_orientation_no_go.json.

## Konsekvens for GTRCMs egentlige åpne mikrohendelsesregel

R27–R31 gir nå en presis matematisk kjede av ikke-primitiv representasjon:
  (komponerbare virkninger og positiv fysisk respondering)
  → GNS Hilbert
  → valgt lokal indefinite CFS-korrelasjon
  → spektral kausalklasse og responskvadratikk
  → egen antisymmetrisk tidsorientering som ikke finnes i ren action
  → mulighet for intern deltagende registrering (krever REAL fysisk kontakt, ikke bare analytikers klassifikasjon).

Dette går lenger enn R25–R27 ved faktisk å vise operatoravledet kausalstruktur og orienteringsfølsomme forskjeller på den samme prosessbaserte representasjonen. Men komposisjonsalgebra, omega, lokal signatur, kompleks fase, universalmål og det som FAKTISK kobler en observatør til C er ennå REP. Ingen entydig GTRCM-GEN, ikke fysisk 3+1, gravitasjon, elektromagnetisme, Born, kosmologisk tidsretning eller alle målte parametre ble utledet.

**Ingen ting er primitive ting.** Her betyr det at fysiske begreper må forankres i VIRKSOM forskjelliggjøring, ikke i en etikett som er tildelt av matematikk. Vår utledning viser matematiske kandidater til de abstrakte forskjellene; P6 krever fortsatt at den observerte forskjellen faktisk gjør noe for den som registrerer den.

## Testbar kildevei, og ikke flere ubegrunnede påstander

Fagdefinisjoner fra CFS forfatterne:
- https://causal-fermion-system.com/theory/math/basic-definitions/
- https://causal-fermion-system.com/theory/math/cones/
- https://causal-fermion-system.com/faq/
- https://link.springer.com/article/10.1007/s11040-025-09505-3
- CFS-artikler om tidsorientering i kontinuum: https://link.springer.com/article/10.1007/s11005-026-02168-3 .

GTRCM kanon i main: GTRCM_KANONISK_GRUNNPROGRAM.md. R1–R27 egne originale forskningsdokumenter på Sølve-grenen; ikke skriv inn i CORE uten uavhengig fysisk kontroll.

R28: 5/5, R29: 5/5, R30: 4/4, R31: 3/3 tester PASS på både Greg og Mac. Fullstendige Python-filer, individuelle testfiler og alle fire JSON-resultatene er på samme egen gren under experiments/soelve. Wolfram verifiserte R30 særlig. Koden rekonstruerer ikke fysisk natur uten de eksplisitte REP-forutsetningene.
