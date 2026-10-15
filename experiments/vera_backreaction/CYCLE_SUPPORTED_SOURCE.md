# Sigrid — en intern syklus opprettholder en kilde; orienteringsprøven avgrenser resultatet

2026-10-15. Betinget DER/REP med numeriske kontroller, ikke full GTRCM-GEN.

## Utgangspunkt og pilene som bevares

Forrige regnerunde (392183a30982e157d44abd211edb5937153fc386, experiments/vera_backreaction/LOCAL_SECTOR_DERIVATION.md) ga lokal, gjensidig påvirkning mellom nodevariabel phi og kantvariabel z, med energibevaring, uskjermet statisk testrespons og lineær langbølget dispersjon. Kilden rho=gBz var balansert, og uten videre virksomhet hadde modellen ingen ikke-triviell stasjonær lokalisert kilde.

Veras foregående arbeid skilte mellom kompakt fase, ikke-kompakt belastning, gapløs transport og en faktisk monopolkilde. Disse skillene beholdes. Målet her er mindre enn gravitasjon: Kan en intern, autonom syklus opprettholde en kilde i én lukket dynamikk?

## Runde 1: La amplituden koble, og bevar fasens symmetri

Behold B fra kanter til noder, L=BB^T og
H0=p^Tp/2+kappa phi^TLphi/2+pi^Tpi/(2m)+Kz^Tz/2-g phi^TBz.

Tilføy én intern todimensjonal oscillator ved kant a. Sett r^2=x^2+y^2 og velg
H=H0+(px^2+py^2)/2+omega0^2 r^2/2+lambda r^4/4-h z_a r^2.

Dette er en valgt koblingslov og en valgt plassering av en intern syklus, ikke spontan generering av individuasjon.

Hamiltons ligninger er
phi_dot=p,
p_dot=-kappa Lphi+gBz,
z_dot=pi/m,
pi_dot=-Kz+gB^Tphi+h r^2 e_a,
x_dot=px, y_dot=py,
px_dot=-(omega0^2+lambda r^2-2h z_a)x,
py_dot=-(omega0^2+lambda r^2-2h z_a)y.

Alle koblinger i utviklingen er lokale på det antatte nettverket. Tilbakevirkningen på syklusen er påkrevd av samme H som gir dens kildedrivning.

Hamiltons ligninger gir dH/dt=0. Rotasjonssymmetrien i (x,y) gir dessuten
J=x py-y px,
J_dot=x py_dot-y px_dot=0.

Koblingen avhenger av r^2, ikke absolutt fase. Den bryter derfor ikke oscillatorens fasesymmetri. Kilden er fremdeles rho=gBz, slik at
rho_dot+Bj=0 med j=-g pi/m,
og 1^T rho=0.

## Runde 2: Finn en eksakt roterende løsning

Søk
x=R cos(Omega t), y=R sin(Omega t),
px=-R Omega sin(Omega t), py=R Omega cos(Omega t),
phi=phi_*, z=z_*, p=pi=0.

Siden r^2=R^2 er konstant, er kildebidraget fra syklusen konstant selv om syklusfasen er i stadig endring.

Feltligningene krever
kappa Lphi_*=gBz_*,
Kz_*-gB^Tphi_*=hR^2 e_a.

Velg nullmiddelrepresentasjon for phi. Definer
P_cut=B^T L^+ B,
S=K I-(g^2/kappa)P_cut.

P_cut er den ortogonale projeksjonen på gradientenes kantdelrom. Ved kappa K>g^2 er S positiv:
S^{-1}=(1/K)(I-P_cut)+[1/(K-g^2/kappa)]P_cut.

Dermed:
z_*=hR^2 S^{-1}e_a,
phi_*=(g/kappa)L^+Bz_*.

Sett chi_a=e_a^T S^{-1}e_a og
lambda_eff=lambda-2h^2 chi_a.

Oscillatorligningen gir
Omega^2=omega0^2+lambda_eff R^2,
J=R^2 Omega.

Dette er en eksakt løsning av hele den autonome modellen. Ingen adiabatisk midling av syklusfasen er nødvendig. L^+ brukes for å konstruere og analysere den stasjonære profilen; det inngår ikke som en global operasjon i utviklingsligningene.

**Resultat H1:** En aktiv intern syklus og en tidsuavhengig kildeprofil kan sameksistere i én gjensidig koblet dynamikk. En konstant profil innebærer ikke at den kildebærende virksomheten har stanset.

## Runde 3: Stabilitet må prøves separat

Minimer de lineære feltvariablene ved gitt r. Feltbidraget blir
-h^2 chi_a r^4/2.

Hele potensialet kan skrives som positive kvadrater i avvikene fra de r-avhengige feltminimaene, pluss
V_eff(r)=omega0^2 r^2/2+lambda_eff r^4/4.

Ved bevart J inngår også den interne rotasjonsenergien:
V_J(r)=J^2/(2r^2)+omega0^2 r^2/2+lambda_eff r^4/4.

Ekstremalpunktet tilfredsstiller
J^2=omega0^2 R^4+lambda_eff R^6.

Ved dette punktet:
V_J''(R)=4omega0^2+6lambda_eff R^2.

Når omega0^2>0 og lambda_eff>0 er dette positivt. Sammen med S>0 gir det et energiminimum ved fast J, modulo den frie syklusfasen og den uniforme phi-modusen. Den siste holdes i sektoren med null uniform impuls. Dette er et betinget stabilitetsresultat for den endelige modellen, ikke bevis for fysisk identitet eller en robust måleklokke.

Hvis lambda_eff<0, er den valgte kvartiske energien ubundet nedenfra langs de minimerte feltprofilene ved stor r. Sterkere kobling kan derfor ødelegge stabiliteten. Et eventuelt høyereordens stabiliseringsledd ville være en ny antakelse.

### Beregnet eksempel

N=32 ring; kappa=K=m=omega0=lambda=1; g=.6; h=.2; R=1.

chi_a=1.544921875,
lambda_eff=.87640625,
Omega=1.3698197874173084,
J=1.3698197874173084,
z_a=.308984375,
V_J''=9.2584375.

Kritisk h for lambda_eff=0 er .5688945076 ved disse øvrige parametrene.

Den fullstendige koblede ODE-en ble integrert til t=50:
- eksakt initialisert syklus: største avvik fra analytisk oscillatorbane 3.86e-14;
- største feltavvik fra stasjonær profil 3.13e-15;
- energiavvik 5.78e-15;
- J-avvik 4.45e-15.

Deretter ble R økt 1 prosent og py justert slik at J ble beholdt. Feltene ble ikke flyttet til et nytt minimum:
- radius var mellom .990072672 og 1.01 i den beregnede perioden;
- positiv lokal kilde var mellom .187059560 og .187994474;
- største phi-avvik var .000196023;
- energiavvik 8.00e-15.

Den numeriske prøven er en endelig forstyrrelsesprøve, ikke dokumentasjon av spontan tiltrekning til løsningen. Modellen er konservativ; ingen dissipativ læring eller konvergens er påvist.

## Runde 4: Kildens romlige struktur setter grensen

Siden B(I-P_cut)=0 og BP_cut=B,
rho_*=gBz_*=[g h R^2/(K-g^2/kappa)]B e_a.

Den eksakte kilden er altså et positivt og et negativt bidrag ved kantens to endepunkter. I eksemplet:
rho_0=+.1875,
rho_1=-.1875,
øvrige rho_i=0 opp til numerisk presisjon.

Intern syklusvirksomhet har nå opprettholdt en lokalisert kilde, men den er en dipol. Netto monopolkilde er null. Dette omgår ikke Veras kildesperre og identifiserer ikke kildetegnene med positiv/negativ fysisk masse.

På en antatt normal 3D-kontinuumsgrense er phi proporsjonal med en derivert av 1/r, altså dipolisk og avtagende som 1/r^2 i potensialet, med vinkelavhengighet. Dette er ikke et isotropt 1/r-potensial.

## Runde 5: To sykluser avslører orienteringsavhengig vekselvirkning

Plasser to slike oscillatorer på ulike kanter a,b. For denne statiske sammenligningen holdes deres radier R_a,R_b fast. Den lineære feltdrivningen er
f=h R_a^2 e_a+h R_b^2 e_b.

Etter eksakt minimering av phi,z er feltenergien
E_min=-f^T S^{-1}f/2.

Kryssleddet er
U_ab=-h^2 R_a^2 R_b^2 (S^{-1})_ab.

For a!=b:
(S^{-1})_ab=[g^2/(kappa K(K-g^2/kappa))](P_cut)_ab.

Dermed bestemmes fortegnet av en dobbeltderivert Green-respons, ikke bare av positive syklusamplituder. For parallelle x-orienterte enhetskanter i et stort 3D-nettverk:
(P_cut)_ab=2G(r)-G(r+e_x)-G(r-e_x).
I kontinuumstilnærmingen G(r)=1/(4pi r):
(P_cut)_ab~-partial_x^2 G
=(1-3 cos^2(theta))/(4pi r^3).

Kryssenergien skifter derfor fortegn med orientering. Den er ikke en isotrop alltid-attraktiv vekselvirkning.

FFT-kontroll på 64^3 periodisk kubisk gitter, samme konstanter og enhetsradier:
avstand | U, separasjon langs x | U, separasjon langs y
2 | +.000626222856 | -.000313068513
4 | +.000069070206 | -.000034492188
8 | +.000007335186 | -.000003624677

Dette er betinget, statisk kryssenergi ved faste radier, ikke en simulering av translaterende syklusorganiseringer. I en full to-sykluslikevekt ved faste J vil radiene også justeres. Beregningen etablerer den orienteringsavhengige feltkoblingen, men ikke translasjonell treghet eller faktiske akselerasjoner.

## Hva regnerundene har endret

H0: Forrige lokale modell hadde gjensidig dynamisk kilde, men ingen ikke-triviell stasjonær kilde uten videre virksomhet.
H1: En rotasjonssymmetrisk intern syklus gir eksakt konstant amplitudedrevet kilde i en autonom, energibevarende komplettering.
H2: Tilbakevirkning reduserer den effektive kvartiske stabiliseringen; syklus og kilde må stabiliseres sammen.
H3: Kilden er en dipol, og to-kilde-prøven gir orienteringsavhengig fortegn. Vedvarende kilde er ikke tilstrekkelig til å forklare gravitasjonsresponsen.

Vi har ikke generert graf, kanonisk algebra, den interne todimensjonale oscillatoren, koblingsloven, eller lokaliseringen fra GTRCMs ontologiske premisser. Ingen fysisk universalklokke antas; t er en representasjonsparameter, og den interne fasefrekvensen er ikke alene en operativ klokkesammenligning.

Det neste skarpe spørsmålet er hvordan en vedvarende lokal positiv respons kan ha en fysisk båret, distribuert motrespons uten at den blir en kompakt dipol eller at en global referanse smugles inn. Det spørsmålet står igjen; denne rapporten påstår ikke at flere kopier av den samme kantdipolen allerede løser det.

Kjørbar kilde: cycle_supported_source.py. Resultater: cycle_supported_source_results.json.

