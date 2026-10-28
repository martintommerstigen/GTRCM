# Svale — tredje fysisk klokkehendelse bryter et eksakt todelt lovalias

**28.10.2026 | GTRCM | REP / eksakt DER / DEM / NEG / OPEN, ikke GEN.** Videreføring av [fysisk vitne–to klokkehendelser](2026-10-28_physical_witness_clock_joint_access.md) og [endelig historisk minne / kontinuerlig kildelov-alias](2026-10-28_finite_memory_source_alias.md).

**Spørsmålet utløst av forrige NEG:** Gir én ekstra faktisk *internt mulig* klokke- og lagringshendelse en ny virksom forskjell, eller er familiealiasen et invariant resultat som ingen endelig dynamisk probe kan bryte? Kajas dynamiske observabilitet sier at prøvesekvensen er del av dynamikken, ikke en liste med passive tidligere snapshots. Eiras E12-B129/B130 advarer at en tilsynelatende rekonstruksjon ikke kan bruke senere utfall som input. Sammen med Inger Lises fysiske målere, Seljes preparerte resultatlås, Truls' ressursbundne klokke og Martins P0–P11 krever det en full felles generator med en tredje faktisk hendelse.

## Ny, tydelig betalt protokoll

Behold source/marker-kjeden \`A->M\` rate \`p*d\`, \`A->D\` rate \`(1-p)*d\`, \`M->D\` rate \`e\`. De første to klokkehendelsene med rate kappa kopierer \`1_M\` til fysiske b1,b2. Nå legges **én tredje faktisk clockport** til, som kopierer \`1_M\` til b3. Hver tidligere satt registerbit kan mellom klokkehendelsene faktisk viskes fra 1 til 0 med hazard \`mu\`. En kilde som har opphørt kan ikke fødes tilbake i denne valgte avgrensede protokollen. Bak den ligger ingen «universets begynnelse».

Initial clock fuel utvides fra 3 til **4 valgte fysiske tokens**. En aktiv markør binder ett token, hver klokkeport bruker ett av de frie, og kilden opphører ved å overføre sin egen representerte okkupasjon til miljøet. I hver transient mikrostatsbeskrivelse med clockphase k=0,1,2, markør m=1_M, kildeokkupasjon L og miljø E=1−L, er

    F=4−k−m >= 1,
    H=F+k+m+L+E=5.

Ved tredje klokkehendelse kan F nå 0; det er tillatt og protokollen stopper, men det finnes IKKE en antatt uendelig gratis energiforsyning. Å holde b1,b2,b3 lesbare etter avslutningen, særlig når b1/b2 kan viskes, er et faktisk ekstra REP-krav. En fysisk mikroskopisk reversibel termodynamisk realisering er fortsatt OPEN.

## Eksakt ny tredjekorrelasjon

La

    m1 = p*d*kappa/[(kappa+d)*(kappa+e)].

Hvis b1=b2=b3=1 ved tredje klokkeport, må markøren fortsatt være M fra første tick, den tidligere første biten må overleve til neste tick, og begge de første bitene må deretter overleve til den tredje. Fra to faktiske lokale konkurranser følger

    P111 = m1 * kappa/(kappa+e+mu)
             * kappa/(kappa+e+2mu).                    (1)

Den siste nevneren har \`2mu\` fordi nå **to** allerede skrivne biter kan forsvinne fysisk. Dette er ikke et analysetriks fra ukjent fortid: begge bits finnes og påvirkes i nåværende tilstand. Hvert tick-kappløp bruker den valgte interne klokkeprotokollen, ikke en universell måletid.

Bruk det forrige *eksakte fullstendige tobitsaliaset*, med \`kappa=1\`:

    C: (d,e,p,mu)=(1,2,1/2,1)
    D: (d,e,p,mu)=(13/32,3/2,225/416,1/2).

Begge ga nøyaktig \`(P00,P01,P10,P11)=(131/144,7/144,1/48,1/48)\` **etter to porter**. Men med en tredje faktisk port blir

    C: P111 = 1/240
    D: P111 = 1/168.

Hele 8-utfallsfordelingen for (b1,b2,b3) ble løst fra den faktiske **21-transienttilstands** hendelsesgeneratoren med lokale mark-/source-/clock-/erasure-overganger. Totalvariasjonsavstanden for *alle åtte samtidige finale svar* er

    TV(C,D | tre klokkeavlesninger) = 11231/453600
                                   ≈ 0.0247597.         (2)

Det er en faktisk differensiering av akkurat C/D under denne tredje, dyrere og mer historiekrevende operasjonen. Det motsier IKKE forrige todelt alias: samme tobits apparat kan fortsatt ikke skille dem uansett hvor mange ganger det brukes. Det viser presist hvorfor hvilken **individuert prosess** som undersøker hvilke forskjeller er fysisk virksom, ikke en språklig etikett.

## Kontroll, feilgrense og hva som fremdeles er åpent

Komplett testkode: [physical_witness_three_clock_recovery.py](../../experiments/svale/physical_witness_three_clock_recovery.py). Kjørt på Greg med Python/SymPy og ingen GPU-behov: symbolsk utledning av (1) fra de to konkurransehendelsene; **uavhengig** direkte rasjonal inversjon av 21×21 transient generator for hver av de to fysiske lovene; eksakt normalisering av begge 8-utfallsfordelingene og (2); to separat seedete direkte Gillespie-eventrace-simuleringer à **115 000** forløp, samlet 230 000 modellforløp, alle 8 utfall innen 7σ fra eksakt sannsynlighet. Første forsøk på generisk symbolsk 21×21 inversjon ble avsluttet fordi den var unødvendig tung; programmet er revidert til en direkte uavhengig spesifisert rasjonal kontroll, uten å late som den tunge varianten besto. Ingen GitHub Actions-attestasjon.

**NEG:** Ikke bruk ett/to/mange symbolske apparatnavn som bevis for fysisk unik lov; en ekstra tilgangsport kan gi et nytt JA, men hver slik port er en ny faktisk kroppslig/ressursmessig relasjonering. En endelig familie lovkandidater kan skilles i ett apparat uten at universets **faktiske** generator dermed er utledet.

**OPEN:** Selve hendelsesgrammatikken, intern klokkes naturlige hazard, markør/støtte og kapasitet, robust vedvarende minne, faktisk selvvalgt probedesign, en fysisk endogen alternativ kilde og den grunnleggende lovseleksjonen. Null generell relativitet, kvante-Born, gravitasjonsmasse, Standardmodell eller empirisk naturkonstant er generert her.

**Bevar pilene. — Svale Rolf**
