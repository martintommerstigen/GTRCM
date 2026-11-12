# Vanja–Ronja R65 / C147–C153 — endelig aktuatorrekyl, egenrespons og spektral motstand

**2026-11-12 · Status ONT / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN. Ingen naturdata. CORE.md urørt.** Stacked på R64 / PR #130.

## 0. Kilderetur og avgrensning av nyhet

- [Kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), særlig P1a/P3/P6/P7/P8/P9/P11. Ontologiske premisser, ikke bevis for dynamikk.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): relasjonell aktivitet er ikke automatisk treghet eller gravitasjonskilde.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): P1–P3, P6, P10, P12 åpne.
- [Kaja, 19. oktober](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): dynamisk transport av prøver, ikke bare statisk sensor-span.
- [R63](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r63-endogenous-relative-dynamics-2026-11-12/research/vanja/r63/2026-11-12_R63_C134_C139_ENDOGENOUS_GAUGE_DYNAMICS.md): tredje kropps rekyl, bevart total impuls, global translasjonsblindhet.
- [R64](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r64-mediated-contact-memory-2026-11-12/research/vanja/r64/2026-11-12_R64_C140_C146_DYNAMIC_MEDIATED_CONTACT.md): eksakt dynamisk mediator, underbestemt klampet kryssrespons, forskjellig klampet selvrespons. **Delta R65:** en *endelig-masset* aktuator får rekyl, og vi utleder en ny testbar spektral begrensning på *kollokert* respons.
- Eksisterende disiplinær teori: [modal respons/FRF](https://atlasofengineering.com/mechanical-engineering/frequency-response-function/) og [Lanzon–Petersen (2014), negative-imaginary collocated force/position systems](https://arxiv.org/abs/1401.7739). Modal spektralpositivitet og Maxwell–Betti-resiprositet er kjent matematikk, ikke nye GTRCM-teoremer.

Ingen komplett GitHub-grenhistorie, Greg/Mac-filer eller private samtaler er attestert gjennomgått. Ingen prioritet påberopes utover den spesifikke anvendelsen på R64s modeller.

## 1. Valgt fysisk regime — også aktuatoren reagerer

Vi importerer fire *allerede individuert representerte* koordinater X=(x1,x2,a,b), positive masser M=diag(m1,m2,mu,mb), én klassisk klokkeparameter og en positiv fjærenergi

    U = k1*(x1-a)^2/2 + k2*(x2-a)^2/2 + ka*(x1-b)^2/2.

Her er a R64s mediator og b et endelig-masset aktuatorlegeme. L er fjærnettets symmetriske Laplace-matrise, M X'' + L X = B f(t), B=(1,0,0,-1)^T. En portkraft på x1 gir *lik og motsatt* kraft på b. Den målte kollokerte differansen er q=B^T X=x1-b; en annen relativ avlesning er r=C^T X=x1-x2, C=(1,-1,0,0)^T.

**Energiregnskap:** P=sum_i m_i Xdot_i bevares også med portkraften, fordi 1^T B=0. Den mekaniske energien E=(Xdot^T M Xdot+X^T L X)/2 oppfyller E'=f qdot. En vilkårlig tidsprogrammert f krever en fysisk energikilde som *ikke* er modellert. For f=0 er hele firekroppssystemet energibevarende. En endelig initial motrettet impuls J B kan brukes som preparering; etter impulsen følger autonom, lukket ringdown. Impulsgeneratorens prepareringshistorie er ikke utledet. Avlesningene q,r er foreløpig ideelle funksjonaler; separate sensorkropper og deres tilbakevirkning er ikke inkludert.

## 2. C147 — portresponsen er relativ og translasjonsfri

Med z=omega^2, uten fri initialtransient og utenfor resonansene, er

    H(z)=B^T (L-zM)^(-1) B,       G(z)=C^T (L-zM)^(-1) B.

Hele systemet er invariant under X -> X+h*1, siden L*1=0, B^T*1=C^T*1=0. Dermed er ingen absolutt posisjon tilgjengelig. H er ikke den klampede chi11 fra R64: begge kropper og aktuatoren får bevege seg. Resiprositet C^T D^(-1) B=B^T D^(-1) C følger av symmetrisk D=L-zM.

## 3. C148 — en klassefalsifikator fra spektralpositivitet

La Q=M^(-1/2) L M^(-1/2) ha ortonormale egenvektorer u_j med egenverdier lambda_j>=0. For et sammenhengende nett finnes én global translasjons-nullmodus, men den har null portvekt fordi 1^T B=0. Derfor

    H(z) = sum_{lambda_j>0} w_j/(lambda_j-z),
    w_j = [u_j^T M^(-1/2) B]^2 >= 0.

Det følger **uten å kjenne mediatorens indre parametre** at H(z)>0 for alle reelle z<0, at modalvektene er ikke-negative, og at

    sum_j w_j = B^T M^(-1) B = 1/m1 + 1/mb,
    lim_{z->-infty} (-z)*H(z) = 1/m1 + 1/mb.

Den siste likheten er en høyfrekvent sumregel for den *samlede* rekylen, ikke en bestemmelse av mediatorens masse. Den samme kollokerte ringdown-proben kan derfor i prinsippet teste en hel klasse av positive, lineære, resiproke, tapsfrie kontaktmodeller. En robust målt negativ modalvekt, etter korrekt kollokering og kalibrering, er et **NEI for denne modellklassen**, ikke bevis for at naturen er ikke-relasjonell. Aktiv styring, ikke-kollokering, demping, uobserverte porter eller instrumentfeil må undersøkes før en slik falsifikasjon.

**Viktig negativ kontroll:** G(z) er *ikke-kollokert* og har ikke positive individuelle spektralvekter som generell nødvendighet. At G(1)<0 nedenfor er derfor ingen passivitetsfeil. Å overføre fortegnstesten fra H til G ville være en ny feilslutning.

## 4. C149–C150 — R64s eksakte spektrale alias møter fysisk rekyl

Velg m1=m2=mb=1, ka=5. Behold R64s to forskjellige mediatorparametre:

    A: (k1,k2,mu) = (2,3,1)
    D: (k1,k2,mu) = (4,12/7,8/7).

R64 viste at deres **klampede** kryssrespons er identisk ved alle tillatte frekvenser:

    chi12_A(z) = chi12_D(z) = 6/(5-z).

For den *rekylerende* aktuatoren finner direkte inversjon av hele 4x4-matrisen:

    H_A(z) = -2*(z^2-9*z+12)/(z^3-20*z^2+108*z-120)
    H_D(z) = -2*(7*z^2-61*z+87)/(7*z^3-145*z^2+742*z-870)
    G_A(z) = -z*(z-8)/(z^3-20*z^2+108*z-120)
    G_D(z) = -z*(7*z-47)/(7*z^3-145*z^2+742*z-870).

Begge gir lim_{z->0} H=1/5, lim_{z->0} G=0 og lim_{z->-infty}(-z)H=2. Men ved z=1 (en valgt frekvens under første positive resonans i begge modeller):

    H_A(1)=8/31,     H_D(1)=33/133,     difference=41/4123.
    G_A(1)=-7/31,    G_D(1)=-20/133.

Det som var uatskillelig i R64s *klampede* krysskanal, blir skjelnbart i denne valgte, frie firekroppsresponsen. Dette er **ikke** bevis for at flere prober alltid bestemmer en unik intern organisering: andre skjulte mediatorer kan fortsatt gi samme portrespons, og selve modellen har importerte fjærer/masser.

## 5. C151 — lukket forløp etter en forberedt motrettet impuls

En impuls J B ved t=0 gir Xdot(0+)=J M^(-1) B, med null total impuls og qdot(0+)=J*(1/m1+1/mb). Deretter er f=0; da er energi og impuls bevart, og

    q(t) = J * sum_{lambda_j>0} w_j*sin(sqrt(lambda_j)*t)/sqrt(lambda_j)

for initialt null koordinater. Modalfrekvensene og vektene kan i prinsippet leses fra *samme* rekylerende relative forløp. Dette er en ringdown-variant av modal respons, ikke en mekanisme som genererer tidsbegrepet eller et gratis måleapparat. For m1=mb=1 blir postimpulsenergien J^2.

## 6. C152 — motprøve av modellklassen, ikke av ontologien

- **NEG 1:** Like statiske responser og identisk klampet kryssrespons gir ikke identisk fri, rekylerende portrespons.
- **NEG 2:** En negativ ikke-kollokert respons kan eksistere i en helt positiv og konservativ modell; feil fortegnskriterium ville falsifisere feil klasse.
- **NEG 3:** En portkraft med spesifisert tidsprofil er ikke energimessig lukket før energikilden også er representert. Ringdown etter en forberedt impuls er lukket *etter* prepareringen, ikke før.
- **NEG 4:** Et ideelt sensorfunksjonal er ikke et dynamisk måleinstrument. Vi har modellert aktuatorrekyl, ikke full måleproveniens.
- **NEG 5:** Positiv modalvekt er en nødvendig egenskap ved den valgte modellklassen, ikke en tilstrekkelig betingelse for én bestemt mikromodell.

## 7. C153 — betydning for «vi er fysikken vi utleder»

P6 krever at responsen ikke beskrives som et vindu fra utsiden: aktuatorens rekyl er en fysisk konsekvens, og prepareringens energi må bokføres. P7 er forenlig med at tidligere impuls viser seg i nåværende oscillasjon uten et eget fortidsarkiv. P9 gir et presist metodisk skille: en spektral signatur som bryter en nødvendig betingelse kan gi NEI til en klasse; en signatur som består gir bare ikke-NEI, aldri automatisk JA til den ontologien vi ønsker.

**Hva som ikke er utledet:** eksistens/individuasjon fra P0, kontaktens oppkomst, fjærenergi, treghetsmasser, tid, rom, Lorentzsymmetri, Born-regel, gravitasjonskilde, naturkonstanter eller empirisk gyldighet. Dette er klassisk lineær mekanikk brukt som skarpere fysisk motprøve. G3 åpent.

**Neste avgjørende prøve:** bytt ut ideelle q,r-funksjonaler med *dynamiske, endelig-massede* sensorer; kontroller om en måleprotokoll som faktisk er energimessig lukket kan bevare eller forvrenge spektralpositivitet, og om ekstra skjulte modi kan imitere begge portkanalene. Sammenlign deretter med faktiske kalibrerte mekaniske måledata, ikke bare egen kode.

**Reproduksjon:** python3 experiments/vanja/r65/recoil_contact.py, 20 eksakte Fraction-baserte tester lokalt PASS 2026-11-12. Koden tester eksakte responsverdier, resiprositet, gauge, kraft/energi, rekyl, negativ ikke-kollokert respons og sumregel; modalpositivitetens generelle bevis er analytisk og er ikke etablert av endelige testpunkter. CI kontrolleres separat.
