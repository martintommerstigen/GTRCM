# GTRCM · Sølve R50–R52 — PROVENIENS SKAL IKKE VÆRE GRATIS

**2026-11-02 · løpende forskning · DER/DEM/NEG/OPEN.** Denne filen fortsetter R49 og den eldre R1–R48-overleveringen. Alle oppdagelser er gjort i avgrenset matematisk CFS spin1 / rank1-Hilbert-modell; ingen utledning av full naturfysikk. Kilde: CFS' faktiske EL og jets: https://causal-fermion-system.com/theory/math/el-equations/ .

## Kjerneproblemet

R49 fant en statisk familie \(\rho_t=(1-t)\rho_A+t\rho_B\) av projektive 2-design på H=C³, med ett og samme atom P0 i begge tiltak, samme masse 1/12, samme kausale virkning S=1/12 og identisk nødvendig førsteordens EL-funksjon. En betinget third-copy kilde–vitnerespons skiller dem *hvis* den samme kildeoppskriften faktisk videreføres tre ganger. Men hvor er denne oppskriften FYSISK i det samme universalmålet? R49 hadde ikke med historikkregisteret som en lokal korrelasjonsoperator.

## R50 · Gjør hvert kildeoppskriftsregister til et faktisk hilbertfaktorbidrag

Velg et eksplisitt kvante-representerbart *ortogonalt register* for 32 distinkte kilde-/instrumentoppskrifter i H_R=C³². For hvert gammelt rank1-korrelasjonsatom P_i=|v_i><v_i|, bruk den nye fysiske modellen

  P_i(lift)=P_i tensor |r_i><r_i|,  <r_i|r_j>=delta_ij

i H=C³ tensor C³²=C^96. A har 12 atom, B har 21, med felles P0-apparatatom og samme register r0 (11 A-only og 20 B-only). Begge beholder P0-apparatmasse nøyaktig 1/12. CFS spindimensjon n=1 for alle rank1-løftede operatorer.

Den EKSAKTE CFS-kjernen endres:

  L(P_i(lift),P_j(lift))
    = (1/2)|<v_i|v_j>|^4 |<r_i|r_j>|^4.

Alle taggede kilder med forskjellige registertilstander mister sin innbyrdes CFS-kryssvirkning. Dette er en KORREKSJON til enhver skjult antakelse om at fysisk proveniens kan legges til et gammelt virkningsminimum uten å endre den fysiske modellen.

Med faktiske R48-vekter:

  S_A(lift)=1/2*[12*(1/12)^2]=1/24
  S_B(lift)=1/2*[9*(1/12)^2+12*(1/48)^2]=13/384
  Cross(A,B)=1/2*(1/12)^2=1/288 (bare felles P0)

For den gamle interpolasjonen som et NYTT løftet mål:

  S_lift(t)=(1-t)^2/24+2t(1-t)/288+t²*(13/384)
           =(79t²−88t+48)/1152.

Minimum innen BARE DENNE 1D-familien er t*=44/79, S*=29/1422. Til forskjell fra R49 er virkningsfunksjonen ikke lenger flat.

En OLD P0 source-probe som ignorert registeret, P0 tensor I_32, har rank32 og kan ikke være ett enkelt CFS spin1 lokalt korrelasjonsatom (ranger max1 positiv og max1 negativ). Den taggede P0-apparatoperatoren alene har null overlap med alle andre ortogonale registeroppskrifter. Derfor kan ikke tidligere observerbarhets- og apparatfortolkning automatisk følge med i et større Hilbert-rom.

**Status R50:** full kode og separat test ligger i experiments/soelve på GitHub. Den eksakte handlingspolynom- og minimumsberegningen ble uavhengig bekreftet med SymPy og Wolfram, men PROGRAMMET har ennå IKKE bestått egen full testkjøring på Greg: overføring av akkurat denne kildefilen ble blokkert. Ikke føres som verifisert programkjøring. Dette er et spesifikt produkt-registereksempel, ikke alle fysiske minner.

## R51 · Selv nytt begrenset minimum feiler CFS' EL

Ved t*=44/79 har det løftede målet 32 gjensidig ortogonale rank1-korrelasjoner med masser:

  P0 apparatus 79/948 (1 forekomst)
  A-only 35/948 (11 forekomster)
  B-SIC-only 44/948 (8 forekomster)
  B-rotated-MUB-only 11/948 (12 forekomster)

Sum 1; action S0=1/2 sum_i w_i²=29/1422. Her er CFS' EL-potential på hvert støttet atom ell(P_i)=w_i/2, ALTSÅ ULIKT på støtte. Dette BRYTER det nødvendige EL-minimumsvilkåret.

Selv når vi holder akkurat SAMME P0 atom og masse fast, gir fysisk tillatt omfordeling delta fra én B-SIC-kilde til én B-rotated-MUB-kilde

  ΔS=-(11/316)delta+delta²<0 for liten delta>0.

Som enda sterkere motprøve: I det samme H=C^96 finnes en ny, tillatt positiv rank1 korrelasjon Q=|e1><e1| tensor |r0><r0|, ortogonal til P0-apparatet (som har e0, samme r0), og ortogonal til alle 31 øvrige resepter (som har andre r-tag). Derfor ell(Q)=0<S0. Omfordeling delta fra B-SIC-source til Q gir

  ΔS=-(11/237)delta+delta²<0.

Begge endringene bevarer apparatet, totalt volum/spor, rank1 og boundedness T=2S<2. R50s begrensede minimum er ikke noen fullt selvkonsistent CFS-løsning.

**Status R51:** 6/6 unit tests BESTÅTT på Greg etter en rettelse av symmetriske SymPy-ekvivalente polynomidentiteter. Eget correction commit finnes. Resultat JSON og full fil testbar på GitHub. Mac-status ikke bekreftet.

## R52 · Delvis fysisk skillelig minne endrer virkningen kontinuerlig

Undersøk mer realistisk EN VALGT kontinuerlig registerfamilie på samme H_R=C³³:

  |r_i(eta)> = sqrt(1-eta)|carrier>+sqrt(eta)|tag_i>,
  0<=eta<=1.

Normalisert, med parvis indreprodukt <r_i|r_j>=1-eta for i!=j, og 1 for samme indeks. Alle 32 oppskrifter har egne tag-indekser, og A/B beholder samme apparat-tag r0 og apparatmasse 1/12. Registertilstander blir fysisk mer skillelige når eta øker, uten å anta perfekte kopier.

Sett f=(1-eta)^4. Ut fra R49s projective 2-design-kryssverdi 1/12 og R50s orthogonale tag-kryssverdier følger nøyaktig:

  S_A(eta)=f/12+(1-f)/24,
  S_B(eta)=f/12+(1-f)*13/384,
  Cross_AB(eta)=f/12+(1-f)/288,
  S_mix(t,eta)=f/12+(1-f)*(79t²−88t+48)/1152.

Dermed

  S_A(eta)-S_B(eta)=[1-(1-eta)^4]/128.

For eta=0 er alle registertilstandene identiske og gammel action-flathet gjenoppstår. For *ethvert* eta>0 blir kildene delvis fysisk skillelige i registeret, og action-degenerasjonen oppheves. Minimering innen denne valgte t-linjen velger t*=44/79 uansett eta>0, men R51 advarer: dette er ikke en full CFS-minimizer over alle operatorer og vektretninger.

Direkte 9×9 projector-tensor-kernelkontroll ved eta=9/25 bekrefter |overlap|^4 og fullt kompatible rank1 CFS-operatorer. Det er et EKSAKT matematisk konstruksjonsresultat, IKKE en thermodynamisk memory cost, ikke en lov som genererer eta eller en faktisk måleprosess, og absolutt IKKE en utledning av Born/GR/QFT.

**Status R52:** 5/5 unit tests BESTÅTT på Greg. Test og kode er fullstendige på GitHub. Mac ikke bekreftet.

## Hva er funnet?

GTRCMs regel om at instrumentet er en DEL av relasjoneringen, kan ikke oppfylles bare ved å gi en analytisk kildesammenheng et navn. Fysisk skillelige provenienstilstander endrer operatoroverlapper, CFS-virkning, stationaritet og hva instrumentet kan registrere. I den testede registermodellen ble derfor R49s tidligere flate virkningsretning fysisk forskjelliggjort av selve registreringsmåten.

Men akkurat den valgte løftingen er heller ikke en reell selvkonsistent løsning under alle variasjoner. **En virkelig mikrohendelsesregel må generere også historikk- og registreringsmekanismene** eller vise hvordan de er virksomme med kilden, ikke låne dem som gratis operatorer.

## Reproduserbarhet

- Kode: experiments/soelve/soelve_r50_provenance_register_action.py
- Tester: experiments/soelve/test_soelve_r50_provenance_register_action.py (ikke maskinverifisert ennå)
- Kode: experiments/soelve/soelve_r51_memory_EL_instability.py
- Tester: experiments/soelve/test_soelve_r51_memory_EL_instability.py (6/6 Greg PASS)
- Data: experiments/soelve/results/r51_lifted_memory_EL_violation_with_apparatus_fixed.json
- Kode: experiments/soelve/soelve_r52_partial_record_response.py
- Tester: experiments/soelve/test_soelve_r52_partial_record_response.py (5/5 Greg PASS)
- R50/R52 JSON publiceres når de er hentet fra en faktisk gjennomført kjøring eller eksplisitt merket kun symbolsk. Ingen fiktive kontrollsummer eller Mac-bekreftelser.

**Neste fysi­ske sperre:** Et apparat kan ikke uten videre få informasjon om HVILKEN ukjent, ikke-ortogonal kildepreparering som var til stede, samtidig som kilden etterlates uendret av en felles unitær interaksjon. Dette bør testes som et reversibelt non-disturbing record no-go med fullt medvirkende kilde+vitne, og som en konstruktiv alternativ protokoll med på forhånd virkelig virksom klassisk oppskriftskontroll.
