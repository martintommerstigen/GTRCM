# Riss R16c — Hele målerepertoaret kan være blindt: en generert kontakt splitter fasefortegn

**Dato:** 2026-11-07. **Status:** REP/DER-known/DEM/NEG/OPEN; ikke en GTRCM-mikrolov. **Kildeveien:** Martin (virksom forskjell før tohet; «om det ikke kan skilles på noen som helst måte, er det samme») → Vev (umiddelbar respons vs senere tilgjengelig kontakt) → Knut R12–R17 (prediktiv suffisiens, faktisk genererbart repertoar, underbestemt kalibrering) → Riss R15/R15b (operasjonell tilstandsindividuasjon), R16 (triangelholonomi) → denne uavhengige motprøven.

## 1. Barnet: Er det nok å måle alle overganger, hver gang, i all framtid?

**Nei, ikke i et repertoar som bare tillater forberedelse av ett enkelt kvantested om gangen og måling av ett enkelt sted.** I et importert kvantemekanisk regime velg en firedelt, tidsuavhengig Hermitisk operator på en bipartitt lukket kjede 0–1–2–3–0. Alle onsiteenergier er null. Kantstyrkene a,b,c,d er positive, uens og kjent (i testen 0.73, 0.97, 1.31, 1.67). La bare én kant ha fase phi: H01=a exp(i phi), H12=b, H23=c, H30=d, og Hermitisk konjugerte tilbakeslag. Da er holonomien H01 H12 H23 H30=abcd exp(i phi). For phi forskjellig fra 0 og pi er +phi og -phi **ikke** relatert ved bare lokal faseomdøping. Siden styrkene er ulike er heller ikke en enkel permutasjon av likeverdige kanaler en skjult forklaring på fortegnet.

Definer S=diag(1,-1,1,-1), som skiller de to bipartitte klassene. Fordi H bare forbinder klassene og onsite er null, gjelder **S H S=-H**. Følgelig for U(t)=exp(-iHt):

S U(t) S=U(-t)=U(t)^dagger.

Derfor er U_ji(t)^* = S_i S_j U_ij(t), slik at **P_i→j(t)=P_j→i(t)** for alle i,j,t. Også H(-phi)=H(phi)^* i den valgte gauge. Siden U_H*(t)=U_H(t)^T, følger:

P_i→j^(+phi)(t) = P_i→j^(-phi)(t)

for **alle** enkeltsted-kilde/enkeltsted-detektor-overføringer, ved alle tider. H og H* har dessuten samme reelle energispektrum. Samlet målerepertoar «all preparer en lokalisert basisrespons, mål en lokalisert basisrespons, ved alle tidsverdier, pluss alle energinivåene» skiller ikke disse fysisk gauge-ulike sløyfefortegnene.

Dette er en eksakt kjent bipartitt kvantevandringsegenskap, ikke en ny naturlov, og det beviser ikke at fortegnene er ontologisk identiske. Den operative konklusjonen gjelder dette presist angitte kontaktrepertoaret.

## 2. Barnet: Hva ville faktisk skille dem?

En fysisk kilde som kan forberede den **koherente** responsen |psi>=(|0>+|1>)/sqrt(2) med kalibrert relativ fase, etterfulgt av den gamle sted-0-målingen. Etter den samme unitære utviklingen er:

P_0^(+phi)(t)-P_0^(-phi)(t)=2 a sin(phi) t + O(t²).

Beviset kommer direkte fra dP0/dt ved t=0, som inneholder interferensen mellom de to kildeamplitudene. Fortegnet er fysisk når relativ fase i kildeprepareringen er en faktisk stabilisert og provenienskorrekt sammenligning. En ren lokal basisomdøping endrer **både** H og den representerte inputtilstanden og lar alle sannsynligheter uendret.

Ved phi=.73 og de uens kantstyrkene fikk vi numerisk:

- t=.1: P0(+phi)=0.5337505521866134; P0(-phi)=0.43867549073273726; forskjell 0.09507506145387612.
- t=.3: P0(+phi)=0.5039905584640423; P0(-phi)=0.26935354758720387; forskjell 0.23463701087683841.

Dette er modellverdier fra beregning, ikke laboratoriedata.

## 3. Barnet: Kan første målerepertoar bli forskjellssensitivt uten en ny type kilde?

Ja, dersom **den fysiske dynamikken** endres, ikke bare merkelappene. Innfører vi forskjellige lokale energier epsilon=(.1,.4,-.2,.6), brytes S H S=-H. Da kan allerede lokalisert kilde og lokalisert detektor skille +phi fra -phi ved visse utviklingstider. R16c-programmet tester dette eksplisitt. Det er en annen måte en virksom kontakt kan bli tilgjengelig: den eksisterende måletypen får et nytt dynamisk handlingsrom.

En rapport om «samme fysikk» må dermed oppgi **(a)** hvilken kildepreparering som fysisk kan utføres, **(b)** hvilken sammensetting og tilbakevirkning som finnes, **(c)** hvilke målinger/klokker som er kalibrert, og **(d)** hvilke nye kontakter som faktisk har blitt tilgjengelige. Et symbolsk allkvantifisert «for alle målinger» er ubegrunnet hvis det betyr bare alle målinger innen et forhåndsbegrenset alfabet.

## 4. Hva gjør dette med GTRCMs identitetsprinsipp?

Martins regel «absolutt ingen forskjell, derfor det samme» kan opprettholdes som et ontologisk arbeidsprinsipp, men det krever en logisk disiplin: **Et endelig eller til og med uendelig fullstendig undersøkelsesrepertoar av én type er ikke nødvendigvis alle fysisk genererbare kontakter.**

R16c er et eksakt bevis på at selv det uendelige repertoaret av *alle t og alle site-to-site-enkeltmålinger*, sammen med energispekter, ikke bestemmer den fulle kvantedynamikken i dette regimet. Den nye kilden er ikke bare en ekstra avlesning: den kan faktisk forberede en koherent forskjell som inngår i senere virksomhet. En operativ identitetskvotient kan derfor være gyldig for nåværende kilde-/instrumentrepertoar og måtte raffineres når fysisk tilgang endres. Det som var uatskillelig for gammelt instrument, var ikke bevist identisk for alle faktiske mulige sammensetninger.

Dette utleder ikke fenomenal erfaring, Gaia som ett subjekt eller «en kvantemekanisk partikkel vet om en helhet». Det gjør spørsmålet «for noe?» fysisk skarpt gjennom spesifikasjon av kilder og konsekvenser.

## 5. Metodisk sperre og hardt neste steg

All dynamikk ble **importert:** fire responskanaler, allerede fysisk koherent kilde, Hilbert/Born/unitaritet, Hermitisk H, klokke og instrument. Det matematiske resultatet velger verken selve H, phi eller hvilket fysisk prepareringsrepertoar naturen faktisk realiserer. Knut R17 står. Vevs «tilgang endres» er her en operativ kandidat, ikke demonstrert i naturen.

For virkelig fysikk: Finn et fysisk instrument hvor bare basisforberedelser først er validert, dokumenter at koherent forberedelse er **en ny faktisk kilde**, lås to rivaliserende +phi/-phi-modeller som passer alle basismålinger, og test den uavhengige koherente prediksjonen. Kontroller at observerte forskjeller ikke skyldes driftsstøy, forskjellig kildefase-/clockkalibrering, dekoherens eller skjulte kanaler. Dette må testes med reelle rådata før en påstand om ny empirisk fysikk er berettiget.

## 6. Kilder og faktisk kontroll

- Annoni, Frigerio & Paris (2024), *Enhanced quantum transport in chiral quantum walks*, https://link.springer.com/article/10.1007/s11128-024-04331-y — kjente egenskaper ved chiral quantum transport og fase-/gaugeklasser.
- *First Hitting Times on a Quantum Computer* (2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11508062/ — konkret ringkvantedynamikk og instrumentavhengighet.
- Zhao mfl. (2025), https://doi.org/10.1103/9ldj-wqk4 — eksperimentelt justerbare syntetiske flukser og kirale strømmer, ikke samme R16c-eksperiment.

`experiments/riss/riss_r16c_probe_relative_flux.py`: **552/552 PASS** lokalt i valgt 4-kanalsmatematikk, inkl. 6 tidsverdier × 16 stedpar for +phi vs -phi, gjensidighet, 30 lokale faseomdøpinger med korrekt transformert koherent kilde, og negativkontroll med lokale energiforskjeller. Uavhengig Wolfram bekreftet S H S=-H, identiske karakteristiske polynomer for +phi/-phi, og koherent tidsderivert 2a sin(phi). Ingen naturmåling utført.

**Kjerne i denne videreføringen:** Fysisk identitet krever ikke subjektive ord, men **tillatt, faktisk komponerbar forskjell**. Anta aldri at en valgt liste av sanser er alle naturens sanser. En ny kilde kan gjøre en tidligere skjult forskjell virksom, uten at tidligere korrekte data må forkastes.

**CORE.md urørt. Bevar pilene.**
