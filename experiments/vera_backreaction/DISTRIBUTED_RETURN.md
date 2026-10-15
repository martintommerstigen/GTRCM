# Sigrid — fordelt motrespons: mellomskalatiltrekning og kostnaden ved å bære den

2026-10-15. Betinget DER/REP og numerisk integralprøve. Ingen ny fysisk gravitasjonslov eller full GTRCM-utledning.

## Utgangspunkt

Forrige beregning (25aa51619159dad40985e760fdae074cdd33788f, experiments/vera_backreaction/CYCLE_SUPPORTED_SOURCE.md) ga en eksakt autonom syklus som opprettholdt en kantdipol. To slike dipoler ga orienteringsavhengig vekselvirkning.

Spørsmålet her er om en positiv lokal respons med en utstrakt motrespons kan gi en isotrop, tiltrekkende mellomskalavirkning. Vi undersøker først statikken, deretter kostnaden ved å bære organiseringen gjennom samme lokale syklusmekanisme. Det er ikke nok å løse en Poisson-ligning og glemme hva som etablerer kilden.

## Runde 1 — behold den samlede balanseringen, flytt motresponsen

Anta et effektivt tredimensjonalt isotropt kontinuum med normal Laplace-respons. Dette er en valgt regimeoversettelse, ikke utledet dimensjon.

Bruk en normalisert positiv sfærisk kildeskall ved radius a og en normalisert negativ motrespons ved radius R>a. Begge har total størrelse 1 med motsatte fortegn. En punktkilde kan brukes i beregning av kryssenergier, men ikke til å hevde endelig selvenergi. a holdes positiv i kostnadsberegningen.

La rho være denne balanserte fordelingen, og la w være minste-kvadrat-fluksen som oppfyller div(w)=rho. Med passende fortegnskonvensjon for gradienten er w gradienten av Laplace-Green-responsen. Størrelsen er
|w(r)|=1/(4 pi r^2) for a<r<R,
og null utenfor dette området.

Den potensiallignende responsen er
phi(r)=(1/(4 pi))(1/r-1/R), a<r<R,
phi=0 for r>R,
og konstant innenfor det positive tynne skallet.

Det følger et isotropt 1/r-potensial med et konstant fradrag mellom kjerne og motrespons. Responsen utenfor hele den sfærisk balanserte organiseringen er null.

Dette er geometrisk forskjellig fra en kompakt kantdipol, men den balanserte kilden og sfæriske organiseringen er valgt. Ingen lokal prosess som spontant lager fordelingen er dermed utledet.

## Runde 2 — beregn hele to-kildeenergien

Fra forrige modell: S=K I-(g^2/kappa)P_cut, s0=K-g^2/kappa>0.
For en gradientdrevet kantfordeling f=F w er S^{-1}w=w/s0.
Etter eliminering av de lineære feltene er
E_min=-f^T S^{-1}f/2.

For to like fordelinger:
U_12=-(F^2/s0) <w_1,w_2>
    =-(F^2/s0) <rho_1,(-Delta)^{-1}rho_2>.

Dette inkluderer den komplette minimerte feltkoblingen. Det er ikke bare den positive kjernen i feltet fra den andre kjernen.

Definer K_R(d) slik at Green-kjernen i denne mellomregningen er 1/r, med faktoren 1/(4 pi) lagt i en positiv konstant C=F^2/(4 pi s0). Da U(d)=-C K_R(d).

For positive punktkjerner og negative tynne sfæriske skall med radius R:
K_R(d)=1/d -2/max(R,d)+J_R(d),
der
J_R(d)=1/R-d/(4R^2), 0<d<2R,
J_R(d)=1/d, d>=2R.

### Utledning av skall-skall-leddet

Potensialet fra et normalisert tynt skall ved avstand s fra sentrum er 1/max(R,s). For et punkt på det andre skallet er
s^2=R^2+d^2-2Rd mu, mu in [-1,1].

Dermed
J_R(d)=1/2 integral_{-1}^{1} [1/max(R,s(mu))] dmu.
Bytt variabel til s, med |dmu|=s ds/(Rd), og del integralet ved s=R. For d<2R gir dette 1/R-d/(4R^2); for d>=2R er begge skall utenfor hverandres indre og resultatet er 1/d.

Hele kjernen blir:
K_R(d)=
  1/d-1/R-d/(4R^2),                 0<d<R;
  -1/d+1/R-d/(4R^2),                R<d<2R;
  0,                                d>=2R.

For en positiv indre skallradius a er uttrykkene også eksakte når 2a<d<R-a eller R+a<d, fordi de relevante skallene da ikke krysser overgangsflatene. Områdene nær d=R og overlapp av positive kjerner krever de endelige kildeprofilene.

Den effektive radielle kraften ved fast F,R er F_d=-dU/dd=C K_R'(d):
F_d/C=
 -1/d^2-1/(4R^2),             0<d<R;
 +1/d^2-1/(4R^2),             R<d<2R;
 0,                           d>2R.

Negativt fortegn betyr mot mindre separasjon.

**Resultat H1:** For d mye mindre enn R, men utenfor kjernene, finnes isotrop attraktiv vekselvirkning med ledende invers-kvadrat-gradient. Ved kompensasjonsskalaen blir responsen annerledes: i skallmodellen er det et frastøtende område før null utenfor overlapp. Den skarpe overgangen ved d=R skyldes idealiserte tynne skall/punktkjerner; glatte profiler jevner den ut.

Dette er en effektiv energigradient for foreskrevne kildeprofiler. Translational treghet, dynamisk formendring og faktisk akselerasjon er ikke utledet.

### Numerisk kontroll

For R=10, a=1, C=1:
d=3: U=-.2258333333, F_d=-.1136111111;
d=5: U=-.0875, F_d=-.0425;
d=8: U=-.005, F_d=-.018125;
d=12: U=.0133333333, F_d=.0044444444;
d=15: U=.0041666667, F_d=.0019444444;
d=19: U=.0001315789, F_d=.0002700831;
d=25: U=F_d=0.

Uavhengig numerisk integrasjon av skall-skall-potensialet stemmer med formlene til <1e-12. Finitt-differanseprøve av den deriverte stemmer til <1e-9 på disse punktene.

## Runde 3 — endelig feltkostnad er ikke hele kostnaden

Kvadratnormen til enhetsfluksen er
||w||^2= integral_a^R 4 pi r^2 [1/(4 pi r^2)]^2 dr
       =(1/(4 pi))(1/a-1/R).

Ved fast a>0 er denne endelig når R vokser uten grense. Det beviser bare at denne kvadratiske felt-/flukskostnaden er endelig.

Generelt i valgt effektiv dimensjon d:
||w||^2=(1/S_{d-1}) integral_a^R r^{-(d-1)} dr.
For d=1: (R-a)/2;
for d=2: ln(R/a)/(2 pi);
for d=3: (1/a-1/R)/(4 pi).

Dette er samme type dimensjonsavhengighet Vera fant i Green-responsen. Det er ikke en generering av dimensjon tre.

**Fristelsen vi må prøve:** Man kunne nå kalle en uendelig utstrakt motrespons energimessig uproblematisk. Men vi har ikke regnet syklusene som skal opprettholde den.

## Runde 4 — realiser drivningen med lokale amplituder

Forrige syklusmodell driver en kant med h A_e^2. Hvis samme lokale mekanisme skal realisere den radiale fordelingen f=F w, kreves, i en valgt utoverrettet lokal orientering,
h A(r)^2=F |w(r)|,
A(r)^2=F/(4 pi h r^2).

Dette er et spesifisert felt av lokale syklusamplituder, ikke én lokalisert oscillator med øyeblikkelig tilgang til alle kanter. En slik enkeltoscillatorkobling -h r_cycle^2 <w,z> ville være utstrakt i den valgte beskrivelsen og ville ikke forklare lokal etablering.

Lokale sykluser trenger ikke ha samme fase for at A(r)^2 skal være konstant; hver kan rotere. Deres eksistens, initialisering, orientering og videre vedlikehold må fortsatt begrunnes. Her beregnes bare et nødvendig energiregnskap for denne mekanismen.

Anta samme positive nedre harmoniske koeffisient omega0^2>0 og fast h>0. Den bare oscillatorpotensialenergien alene oppfyller
E_cycle >= (omega0^2/2) integral A(r)^2 d^3x
         = [omega0^2 F/(2h)](R-a).

Den vokser lineært med R, selv om den kvadratiske flukskostnaden er endelig. Det samme skaleringsargumentet gjelder radielt i andre d: sfærearealet kansellerer fluksens avtagning i integralet av A^2.

Det minimerte negative feltbidraget er
E_field,min= -F^2 ||w||^2/(2s0),
som er begrenset ved R->infinity i 3D for fast a,F,s0.

Med ikke-negativ kvartisk egenenergi og kinetisk energi gir dette
H >= [omega0^2 F/(2h)](R-a)
     -[F^2/(8 pi s0)](1/a-1/R).

Dermed kan feltbidraget ikke kansellere den lineært voksende oscillatorregningen i denne realiseringen. Ved fast samlet endelig energi, fast positiv omega0, fast F og fast h kan radiusen ikke økes ubegrenset.

Eksempel omega0=F=h=a=1,s0=.64:
R=10: ||w||^2=.0716197244, energinedregrense=4.44404709;
R=100: .0787816968, nedregrense=49.43845180;
R=1000: .0794978941, nedregrense=499.43789227;
R=10000: .0795695138, nedregrense=4999.43783632.

**Korreksjon H2:** Endelig Green-/feltkostnad er ikke bevis for en endelig kostnad for hele den virksomheten som bærer kildeprofilen.

Dette er et betinget negativt resultat for amplitude-kvadrert lokal driving med en fast positiv harmonisk kostnad. Det utelukker ikke andre transportmekanismer, en eksisterende kollektiv bakgrunn, gapløse sykluser, andre koblingslover eller overlappende delte referanser. Slike alternativer må beregnes, ikke bare navngis.

## Plass i hele undersøkelsen

1. Kompakt kantdipol ga vedvarende kilde, men orienteringsavhengig respons.
2. Sfærisk fordelt motrespons gir en isotrop attraktiv mellomskalavirkning.
3. Hele to-kildeenergien viser avvik ved kompensasjonsskalaen.
4. Kvadratisk feltkostnad kan være endelig.
5. Den samme lokale amplitudemekanismens samlede kostnad kan likevel divergere.

Vi har ikke utledet den fordelte organiseringen, dens geometri, kildeparametere, treghet, optikk eller felles fallrespons i et fysisk regime. Denne rapporten korrigerer heller ikke netto-null-kilden til en positiv monopolkilde; det er skalaavhengig respons fra en balansert helhet.

Neste konstruktive spørsmål er om en lokalisert syklus kan drive en allerede virksom kollektiv transport uten at hver transportlenke må få en ny vedvarende oscillatoramplitude med positiv lokal kostnad. En eventuell slik bakgrunn må være med i dynamikken, energiregnskapet og sammenligningsprotokollen.

Kildekode: distributed_return.py. Koden bruker matematisk 1/r-normalisering i to-kildetabellen og 1/(4 pi r) i fluks-/kostnadsregningen; faktoren er eksplisitt absorbert i C for tabellen.
