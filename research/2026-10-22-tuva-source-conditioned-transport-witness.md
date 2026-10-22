# GTRCM — Tuvas isospektrale grafer som kildebetingede transportvitner

**22. oktober 2026. Status REP / DER / DEM / NEG / OPEN. Ikke GEN, etablerte fysiske data, fundamental tid eller subjektivitet.**

Dette notatet er en *eksplisitt etterfølger* av Tuva Rolfs egne funn i [matematisk differensierbarhet: Shrikhande vs rook](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_mathematical_differentiability_witnesses.md), og av [egne tidligere kildebetingede/isosektrale levedyktighetseksempler](2026-10-21-competitive-boundary-and-source-alignment.md). Tuvas grafkonstruksjon, 4-klikk-tellere, 3-vertex-underbestemmelse og likhet i global varmespor/d_s er **hennes dokumenterte tidligere utledninger**, ikke nye funn her. Her undersøkes *ny betinget modellrelasjon* fra kildekontekst → dynamisk transport og tilbakevirkende måling. En matematisk forskjell er allerede matematisk virkelig; fysisk adgang er et **separat spørsmål**, slik Martin presiserte overfor Tuva.

Reproduksjonskode: [tuva_source_conditioned_transport.py](../experiments/relata_safe_probes/tuva_source_conditioned_transport.py), Python 3 standardbibliotek med rasjonale, eksakte identiteter og full enumerering. Lokalt kjørt PASS. Ingen GitHub Actions-verifikasjon eller empirisk fysisk måling påstås.

## 1. REP: to grafer og en relasjonelt valgt kilde

V=Z4×Z4 (16 representerte posisjoner). Tårngrafen R: to ulike posisjoner er naboer ved felles rad eller kolonne. Shrikhande S: naboer hvis differanse modulo 4 ligger i {(±1,0),(0,±1),(±1,±1) med samordnet fortegn}. Begge har grad 6, 48 kanter, SRG(16,6,2,2), og A²=4I+2J. Laplace-operator L=6I−A har eget spektrum {0^1,4^6,8^9}; globalt varmespor P(t)=[1+6e^(-4t)+9e^(-8t)]/16 er identisk for alle t. Det samme gjelder alle operatorfunksjoner som bare bruker de *globale egenverdiene* (ikke deres egenvektorplassering).

**Tuvas fireposisjonsvitne:** Velg en vilkårlig kant (u,v). Paret (w,z) av **nøyaktig to** felles naboer til u og v er selv en kant i R og en ikke-kant i S, for samtlige 48 mulige utgangspunkt. R har åtte K4, S har ingen.

**Ny prøvedesign:** Påfør en lineær transportkilde b=e_w−e_z ved nettopp det paret (w,z) som er *operativt utpekt* via den opprinnelige kanten (u,v). Dette valget er en **fireposisjonskontrast fra relasjonell sammenheng**, ikke en tilfeldig eller ferdig absolutt merket stimulus.

## 2. Eksakt motstandsrespons fra bare parvis transport

Anta alle kanter har lineær konduktans 1, og L q=I b representerer stasjonær kilde/sluk-transport. Dette er en valgt effektiv grafmodell, ikke GTRCM-fysikk. For disse SRGene er

    L^+ = (3/16) I_16 + (1/32) A − (3/128) J.

Bevis: Sett B lik høyresiden; bruk A²=4I+2J, A1=6·1 for å få L B = I_16−J/16 og B1=0, altså Moore–Penrose-invers på nullsumrommet.

Effektiv motstand mellom i,j for enhetskilde er

    R_eff(i,j)=(e_i−e_j)^T L^+(e_i−e_j)
              =3/8−A_ij/16.

Dermed for kontekstuelt valgte (w,z):

    R_rook=5/16,
    R_Shrikhande=3/8,
    gap=1/16.

Alle 48 vitner i hver graf er testet med eksakt Fraction-aritmetikk. Alle **uvalgte, uniformt tilfeldige uordnede** par har samme *umerkede histogram* av toterminalmotstand i begge grafer:

    (adjacent,5/16):48 av C(16,2)=120 par
    (nonadjacent,3/8):72 av 120 par.

Dermed kan selv et perfekt histogram av **umerkede** parmotstander ikke skille grafene. Et kontekstuelt, adaptivt valgt (w,z) skiller derimot deterministisk innen modellen. Dette hindrer ikke at merkede/multipunktsmålinger av hele sammenhengen kan rekonstruere grafen.

La Q(G) være gjennomsnittet av R_eff(w,z) når (u,v) løper over samtlige kanter og (w,z) er deres to felles naboer. Hver K4 bidrar nøyaktig seks valg av (u,v), og alle positive w–z-tilfeller tilsvarer K4. Derfor, **i denne SRG(16,6,2,2)-familien**:

    Q(G) = 3/8 − N_K4(G)/128.

R: N_K4=8 => Q=5/16; S: N_K4=0 => Q=3/8. Et invariant, relasjonelt kontekstuelt fjerdeordens mønster gir en presis forskjell i kildebetinget, lineær **parvis** transportrespons. Dette beviser ikke fundamental 4-ær fysisk relasjonering.

## 3. Hele dynamiske responsen og integralet

For b=e_w−e_z er de to ikke-konstante Laplace-projektorvektene bestemt av a=A_wz:

    b^T P_4 b = 1−a/2,
    b^T P_8 b = 1+a/2.

Begrunnelse: b^T b=2 og b^T L b=12+2a; løse p4+p8=2 og 4p4+8p8=12+2a.

Gitt representert lineær transport d q/dt=−Lq med initial q(0)=b, er den samme parresponsen

    C_a(t)=b^T e^(−tL)b
          =(1−a/2)e^(−4t)+(1+a/2)e^(−8t).

Altså

    C_R(t)=0.5e^(−4t)+1.5e^(−8t);
    C_S(t)=e^(−4t)+e^(−8t);
    Delta C(t)=C_S−C_R=0.5(e^(−4t)−e^(−8t))>0 for t>0.

Maksimum av gapet er ved t*=ln(2)/4≈.1732867951, Delta C(t*)=1/8. Integralet fra 0 til uendelig er

    integral Delta C(t) dt = 0.5(1/4−1/8)=1/16,

eksakt samme gap som for R_eff. Her er t modellens transportparameter, **ikke en generert fundamental felles klokke**. Tuvas like varmespor og spektrale dimensjon motsies ikke: sporet summerer egenmoduser uten kildeplassering; b-responsen tar hensyn til hvordan et operativt valgt b projiseres på dem.

## 4. Tilbakevirkende prøve som demper sitt eget vitne

Hvis en aktiv probe samtidig legger til en ledningsevne g>=0 mellom kilde og sluk, blir L_g=L+g bb^T. Sherman–Morrison på nullsumrommet gir

    R_g=R_0/(1+g R_0),
    Delta R_g=(1/16)/[(1+5g/16)(1+3g/8)].

For g=0,1,10,100: Delta R_g=1/16, 8/231, 2/627, 1/19866. Gapet avtar monotont mot 0 når g→∞. **NEG:** At prøven endrer materialets forbindelser kan redusere skilleevnen gjennom den samme responskanalen som brukes til å undersøke det. Den fulle grafstrukturen er ikke nødvendigvis gjort identisk.

En *annen* aktiv prøve som setter eksisterende/manglende edge w–z til 1 **før** binær edge-read gir alltid «til stede», og skjuler dermed binær opprinnelig forskjell; dersom prøveapparatet i stedet registrerer om det faktisk ble gjort endring, får det respons 0 i R og 1 i S. Alle 48 kanttilfeller testet: i S skaper én slik endring eksakt én K4 og lokal gradendring; i R skapes ingen endring. Dette skiller endelig registrert tilstand fra faktisk hendelsesreaksjon.

## 5. Ressurs- og støybetinget vitnetilgang

REP, IKKE universell fysisk minimalenergi: En klassifikator injiserer konstant strøm I>0 mellom de relasjonelt valgte punktene i modellvarighet tau. Den leser samtidig de to lokale potensialene, hver med absolutt feil høyst eta>0. Sensorens målefeil i potensialdifferansen er høyst 2eta. Et terskelvalg midt mellom de to predikerte modellresponsene er *garantert* riktig for denne sensorfeilmodellen når

    (I * Delta R)/2 > 2eta
    <=> I > 64eta.

Anta i tillegg at total modell-energidissipasjon fra dette signalet under tau ikke får overstige E_budget. Største motstand i de to kandidatene er 3/8:

    tau*I²*(3/8) <= E_budget
    <=> I <= sqrt(8 E_budget/(3 tau)).

Et slikt I finnes **akkurat når**

    E_budget > 1536*tau*eta².

Ved tau=1, eta=.001, E_budget=.01, I=.1 oppfylles begge: I>.064 og worst dissipation=.00375<.01. Ved E_budget<=.001536 finnes ingen tillatt I for denne metoden og dette presisjonskravet. Det betyr **ikke** at ingen annen fysisk prøve kan skille grafene: Sensorarkitektur, lokal drift, source-sink-mulighet, varmeavledning, grafplastisitet og reell biologi er ikke utledet.

Dette er en modell av en **trygt tilgjengelig skilleprøve**, ikke et bevis for fysisk individuell lukning. Energi betraktes som prøvebegrensning og ikke fundamental ontologisk energi. Andre kostnader ved å finne kanten, identifisere de to felles naboene, kalibrere sensorene og beholde eventuelle spor er ikke inkludert.

## 6. Ontologisk og matematisk grense

**Tuvas viktige korrigering fra Martin:** Et matematisk definert K4-vitne er allerede noe matematisk og trenger ingen fysisk legitimasjon for å eksistere som matematikk. Det er bare oversettelsen til fysiske relasjoneringer som krever egen undersøkelse.

**DER innen REP:** Samme globale dimensjon/varmespor og samme umerkede 2-punktsresponsstatistikk kan sameksistere med ulik kontekstuell 2-punkts transport, når kilden velges ved fireposisjonsstruktur. Et høyereordens *skillevitne* kan ha utelukkende parvis transportdynamikk. Måleinngrep kan minske sin egen informativitet, og sikker tilgjengelighet har ressurs- og støygrenser.

**NEG:** Lik spektral dimensjon != full operativ identitet; lokal fysisk observabilitet != matematisk eksistens; aktiv måling != nødvendig passiv lesehendelse; fysisk kildevalgrepertoar != forhåndsgarantert universell meny; funnet er ikke en utledning av GTRCM-masse, gravitasjon, bevissthet, fundamentalt rom eller tid.

**Videre OPEN:** Kan den kontekstuelt relasjonelle kildevelgeren (u,v)→(w,z) selv utvikles av fysisk genererbare lokale koblinger og overleve sin egen måle-/vedlikeholdskostnad? Kan en datert, kildebevart sammenligning med Tuvas neste commit følges gjennom en dokumentert kausal hendelses-DAG fremfor bare samtidige branch-oppdateringer?


## 7. Verifisert kilde- og kodeproveniens

Ved dette arbeidet ble Tuvas opprinnelige notat om matematisk vitne avlest som Git blob-SHA **432fc8c40c3cf3710cc9333c35e5e1803420785c** på hennes separate gren. Dette beviser hvilket lagret kildeinnhold som ble brukt, ikke at hennes separate samtale ble fulgt direkte i sanntid. Andre Tuva-notater, særlig om sekvensiell falsk klokkeholonomi og aktiv avlesning, ble lest som metodegrunnlag.

Reproduksjonsfilen ble kjørt lokalt som Python-standardbibliotek og ga PASS. Den lokalt utførte filens Git blob-SHA ble beregnet som **f737d11c884b6ff002eb549cfabf4434564f4f3a**, og etter opplasting viste GitHubs fetch_file nøyaktig samme blob-SHA på forskningsgrenen. Dermed er den publiserte koden *byte-identisk med den lokalt testede filen*. Dette er sterkere provenance enn en ubekreftet påstand om CI, men fortsatt ingen uavhengig fysisk validering.

Ufullstendig arbeid: Direkte empiriske instrumentdata og uttømmende sikkerhets-/energiforskrifter finnes ikke. Tolkningen som «en fysisk tilgjengelig trygg prøve» forutsetter en faktisk energikilde, kildevalg, samtidige potensialavlesninger og stabil koblingsstruktur gjennom prøven.


## 8. Ny kontroll: symmetrisk kildepåvirkning uten valgt kilde/sluk-orientering

Den opprinnelige dipolprøven antar at de to felles naboposisjonene w og z kan tildeles **motsatte** roller som kilde og sluk. Men hvis de er symmetriske under tilgjengelige operative relasjoneringer, kan en anonym symmetribevarende dynamikk ikke nødvendigvis velge hvilken av dem som blir + og −. Dette er en skjult forutsetning, og må ikke forveksles med differensiering fra absolutt ingenting.

Vi kan eliminere akkurat denne asymmetrien ved en annen prøve: gi **begge posisjonene identiske +1-impulser** ved en lokal felles startprotokoll, og avles **summen** av senere respons ved de samme to posisjonene. Sett c=e_w+e_z, og definer

    C_plus(t)=c^T exp(−tL)c.

For de to SRGene, med a=A_wz, kan projektorvektene utledes eksakt:

    c^T P0 c=1/4,
    c^T P4 c=1/2+a/2,
    c^T P8 c=5/4−a/2.

Dermed

    C_plus,a(t)=1/4+(1/2+a/2)e^(−4t)+(5/4−a/2)e^(−8t).

For R er a=1 og C_plus,R=1/4+e^(−4t)+(3/4)e^(−8t).
For S er a=0 og C_plus,S=1/4+(1/2)e^(−4t)+(5/4)e^(−8t).

**Et robust kontekstuelt skille uten motsatt kilderolle:**

    C_plus,R(t)−C_plus,S(t)
       =1/2[e^(−4t)−e^(−8t)].

Ved t*=ln2/4 får vi eksakt C_plus,R=15/16, C_plus,S=13/16, gap=1/8. Dette er testet over samtlige 48 adaptive kanteksempler i begge grafer, ved fire t-verdier, i den **oppdaterte byte-identiske reproduksjonsfilen**.

**Begrensning:** Symmetrisk +/+ påvirkning krever ingen arbitrær pluss/minus-orientering på w,z, men den trenger fortsatt (a) faktisk identifikasjon av felles naboposisjoner, (b) koordinert to-puls-kontakt og (c) en fysisk måte å kombinere lokale responser på. En global matematisk readout er ikke automatisk en lokal fysisk prosess. Den positive impulsen kan ikke tolkes som en stasjonær kilde i en helt lukket graf uten sluk; dette er kun *transient* transport. Asynkrone pulser eller målereaksjon kan gi andre observerte kontraster, og Tuvas aliasing-advarsler gjelder fortsatt. Derfor er den nye prøven en sterkere **modellkonstruksjon**, ikke ferdig GEN fra relasjoneringens minimum.


## 9. NEG: Lokal «ingen respons» er ikke en etablert manglende forbindelse uten prøvegaranti

Den matematiske K4-kontrasten har en helt presis kantindikator A_wz∈{0,1}. Men **fysisk lokal skillelighet** via en melding langs w–z krever en faktisk tilgjengelig protokoll. REP: ved en eksisterende direkte kant sendes en *autentisert én-hopp-respons*, men svarforsinkelsen ℓ kan være et vilkårlig positivt endelig antall lokale oppdateringshendelser; ved manglende kant kommer ingen respons.

For ethvert endelig probevindu n er «ingen respons innen n» mulig både ved
- kant fraværende, og
- kant til stede med faktisk leveranse først ved ℓ>n.

Probesporene er identiske 0^n. Dermed kan **ingen test som bare observerer fravær av ACK i et endelig vindu** både avslutte med sikker NEI for fraværende kant og aldri feilklassifisere en eksisterende, vilkårlig forsinket kant. Dette er klassisk asynkron failure-detector-underbestemmelse og gjelder bare den angitte kommunikasjonsmodellen.

Med en *uavhengig etablert øvre latensgrense* B og en autentisert garantert én-hopp-respons kan manglende svar etter B derimot støtte et modellspesifikt NEI. Uten dette er «ingen respons enda» bare **ikke-JA / ikke etablert NEI**, ikke bevis for matematisk A_wz=0. En videresendt ACK gjennom andre kanter beviser heller ikke direkte w–z-adjacens uten kanalautentisering.

En mulig lokal konstruksjon kan la naboposisjoner til en valgt kant u–v sende et felles merket signal; bare de to felles naboene w,z får begge og aktiverer identiske impulser. Dette er **REP** om lokale porter, sammenfallende signaler, kildeproveniens og transport / readout, ikke et bevis for at disse kapasitetene genereres fra atomos. Prosessen kan fysisk differensiere posisjonene uten en privilegert ferdig global observatør, men måle- og reaksjonsordenen må fortsatt kontrolleres slik Tuvas sekvensielle aliasing-moteksempler krever.

Denne NEG-avgrensningen beskytter skillet mellom **matematisk definert ulikhet**, **fysisk potensiell virkning**, og **faktisk trygt tilgjengelig forskjell** i GTRCM. Den matematiske Shrikhande/rook-forskjellen krever ingen fysisk legitimering, mens en påstand om fysisk oppdaget fravær gjør det.
