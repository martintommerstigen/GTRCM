# Truls — observatøren er del av prosessen: fysisk kontakt, arkiv, energi og videreføring

**28. oktober 2026. Status: SRC, REP, betinget DER, DEM, NEG, OPEN. Ikke GTRCM-GEN eller empirisk full fysikk.**

## 0. Kilder og prioritet

Bygger på Vilde Rolfs opprinnelige copy-birth-grammatikk, Truls' kritiske q-klikk K=2q og aktive selvfornyende tofronter, Inger Lises bevis for q-potens-sti og fysisk begrenset apparattilgang, og Seljes fullt innvevde kildemåler og korrigerende handlinger. Disse arbeidene forblir deres egne.

Kilder:
- [Truls, egen tidligere tofront og klokke](2026-10-28_moving_front_embodied_observer_information_horizon.md)
- [Inger Lise, observatør i samme prosess](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_helhet_observer_in_the_same_relational_process.md)
- [Selje, differensiering og to fysisk ulike korrigeringer](https://github.com/martintommerstigen/GTRCM/blob/selje/gtrcm-observer-inside-full-physics-audit-2026-10-27/research/selje/2026-10-27_full_physics_observer_in_reality/SELJE_RELATIONAL_DIFFERENTIATION_DERIVATION.md)
- [Martins GTRCM-kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md)

Denne kontrollen gjør kilde, fysisk kontakt, mottakerregister, ekstra arkiv, fysisk klokkemarkør, aktiverte/dormante deltagere og deres aktuelle energireserver til komponenter i SAMME valgte mikrotilstand. Ingen utenforliggende analytiker får lov til å registrere signalet som om rapporten ikke trengte et aktuelt fysisk register. Programmets fulle tilstandsinspeksjon er BARE beviskontroll, ikke observatørens sansning.

## 1. Betinget bevis: beholdt kontakt kan stoppe begge aktive fronter

Velg q>=3, K=2q, den allerede differensierte q-potensen av en sti, og to aktive fornyende q-klikker. Den venstre fysiske sender-tuppen har grad K-1 og én ledig gradport. Etter k fødsler på høyre front kan den kontakte nøyaktig m=q-k-2 umettede mottakere i den høyre aktive q-klikken, rangert j=1,...,m. Mottaker j har grad K-j og j ledige porter.

Gjør en EKSTRA valgt fysisk hendelse av type B: en allerede eksisterende nabokant gir kontaktadgang, men en ny, typed fysisk kontaktbinding RESERVERER en ledig gradport ved BEGGE ender, i tillegg til å skrive et faktisk forberedt mottakerregister (scratch) via kildebiten. Den nye kontakten inngår IKKE som en ekstra q-klikk-strukturbond. Dette er en modell av kapasitetskrevende måling, ikke en universell måleregel.

Da blir avsenderen umiddelbart mettet (venstre front stopper). Den høyre kontaktnoden får grad K-j+1. Hvis j=1 stopper den høyre fronten umiddelbart; hvis j>1 vil j-1 påfølgende høyrefødsler fylle denne noden ett generasjonsledd tidligere enn uten kontakten og etterlate ingen tillatt q-klikk. Andre kryssklikker oppstår ikke, siden en typed kontaktbinding ikke skaper en ny q-strukturkant.

**DER for en beholdt kontakt uten egne reparasjons-/invershendelser: Etter måling kan det gjennomføres nøyaktig j-1 ytterligere q-fødsler (forutsatt tilgjengelig drivstoff), og dermed høyst q-3.**

Greg testet faktiske grafnabosett, alle grader og alle q-klikker for q=3..17, k=0..q-3 og j=1..q-2-k. Det gav **680/680 PASS** med nøyaktig j-1 påfølgende tillatte fødsler, og til slutt null. Se [uavhengig fullgraf-kontroll](../../experiments/truls/2026_10_28_moving_front_observer/post_contact_graph_exhaustive.py).

Dette er IKKE en generell påstand om at observasjon ødelegger relasjonering: den gjelder kun en kontakt som fysisk beslaglegger de samme gradportene som fødselsgrammatikken krever.

## 2. Ett eksplisitt bevarende kilde–måler–klokke-regnskap

Velg en fysisk mikrotilstand X=(G_struct, fysisk eksisterende aktive og dormante vertexplasser, f_v, typed_contact, source_bit, scratch_bits, archive_bits, clock_marks, f_clock). ALLE disse er valgt REP. Det som senere betegnes nyfødt, er her aktivering av en PRE-EKSISTERENDE dormant deltagermulighet, ikke skapelse fra en ontisk intet-tilstand. Hver vertex, også dormant, har et faktisk på forhånd innregnet endelig ikke-negativt heltallsbrensel f_v. Registerbiter og lokale operasjonsmuligheter finnes fysisk. Klokken er et lokalt register, ikke universell metrisk tid.

Velg modellenergien én token per ny link/markør og definer auditfunksjonen

**H = E_struct + C_contact + clock_marks + sum_v f_v + f_clock.**

H er en SUM av aktuelt fysiske egenskaper, ikke en global instruktor som bestemmer hvilke hendelser som er tillatt. Hver lokal handling velger bare faktisk tilgjengelige naboer og lokale ressurser:

1. På en tilgjengelig q-klikk gir hver av q parent-deltagerne ett eget f_v-token. En dormant deltaker aktiveres og knyttes til dem med q nye struktur-bindinger. Delta E_struct=q, Delta sum f_v=-q.
2. Fysisk målekontakt B reserverer to endepunkters gradporter; én typed binding oppstår, og avsenders f_sender reduseres med én. Scratch-bit flippes ved et faktisk lokalt XOR med source_bit. Delta C_contact=1, Delta f_sender=-1.
3. Fysisk referanseklokke flytter ett eget f_clock-token til ett nåværende clock_mark: Delta clock_marks=1, Delta f_clock=-1.
4. Et faktisk lokalt logisk signal fra scratch til et PREPARERT arkivregister er en reversibel XOR. Denne valgte bitmodellen har degenerert energi og Delta H=0. Det er ikke et bevis om universelt tapsfri logikk eller fri reset.

H er eksakt konstant under alle disse hendelsene OG de spesifiserte inverse operasjonene. Den eksterne testkoden kontrollerer H etter hvert hendelsesledd, men denne testinspeksjonen gir ikke modellens deltaker ekstern innsikt. På Greg gav den hele mikrotilstandskontrollen **680/680 PASS**, inkludert klokke, source- og receiver-bit, typed binding, lokal energi, aktiveringer og full invers tilbake til identisk initialtilstand. Kode: [closed_ledger_probe.py](../../experiments/truls/2026_10_28_moving_front_observer/closed_ledger_probe.py).

**NEG som ble oppdaget i første kontroll:** Da dormante vertexplasser var representert med f_v=0, var et nytt grafisk tillatt steg IKKE fysisk gjennomførbart: den nyaktiverte deltageren manglet energi til en følgende fødsel. Programmet stoppet på en fysisk energiassert før grafens matematiske videreføring var oppbrukt. Dette er et reelt krav, ikke bare en programmeringsdetalj. Den korrigerte kontrollen teller reelle pre-eksisterende energiressurser hos alle dormante deltakere fra starten.

**DER med lukket endelig energibudsjett:** Så lenge nye strukturelle bindinger hver har positiv valgt energi 1 og ingen strukturelle inverse, drivstoffresirkulering eller energitilførsel gjennomføres, er antallet netto nye q-fødsler begrenset ved

**q*N_birth + C_contact + clock_marks <= H_initial - E_struct,initial.**

Dette falsifiserer enhver ukvalifisert påstand om fysisk evig monoton vekst fra det tidligere K=2q-S=konstant-teoremet. Grafisk selvfornyelse er IKKE det samme som en faktisk generator som også genererer sitt eget fysiske energitilfang. En fullt reversibel prosess kan derimot ha ubundet mange sykliske hendelser uten ubundet NETTO bondvekst; ikke forveksle disse.

## 3. Konstruktiv NEG: måling kan bevares UTEN permanent portødeleggelse

La den fysiske senderbiten s=1 allerede finnes. Forbered et fysisk scratch=0 ved mottaker, pluss en annen aktuell, blank arkivbit a=0 SAMME STED. Utfør følgende REELLE lokale hendelsessekvens:

- B-kontakt fra sender til mottaker: scratch=1, én port beslaglagt ved hver ende; midlertidig svekket/ødelagt fødselsrepertoar.
- Lokal reversibel CNOT scratch→archive: scratch=1, archive=1.
- Reverser den faktiske B-kontakten: scratch går tilbake til 0, typed binding fjernes, avsenderens lokale fuel returnerer, begge gradporter blir frigjort. **Archive forblir 1.**

Etter denne sekvensen har kilden og begge fronter akkurat SAMME struktur, lokal fuel, totale H, tilgjengelige q-klikker og kildebit som før kontakten; den nåværende archive-bitten er derimot VIRKSOM forskjellig. H er fortsatt konstant. En faktisk høyrefødsel ble gjennomført og reversert mens archive=1 uten å ødelegge arkivet.

Den HELE protokollen kan også reverseres ved ny reell B-kontakt, ny CNOT scratch→archive (1→0) og ny invertert B-kontakt. Arkivskillet slettes da gjennom FYSISKE hendelser, ikke et magisk utenfra-minne.

**680/680 fysisk mikrotilstands-PASS på Greg.** [copy_archive_release.py](../../experiments/truls/2026_10_28_moving_front_observer/copy_archive_release.py).

Dette er et eksakt moteksempel til «målingen må bevare den samme destruktive kontakten for at dens spor skal bestå». Det er ikke et bevis på at fysisk minne, blank preparering eller reset er gratis. Den ekstra fysiske arkivgraden ble lagt inn som et faktisk premiss. Dersom alle fremtidige uavhengige observasjoner skal lagres, kreves nok forskjellige nåværende minnetilstander eller en lovlig prosess for å håndtere og korrigere de gamle sporene.

I tillegg har de to fullt fysiske tilstandene før og etter prosessen IDENTISK fødsel-kvotient og identisk H, men en lokal arkivstyrt respons kan skille dem. Dette gjør Eiras og Seljes viktige skille presist: operativ ekvivalens avhenger av hele repertoaret av VIRKSOMT mulige inngrep, ikke en utvendig analytikers grovmåling.

## 4. Samme første registrering, ulike senere virkelige konsekvenser

La begge faktisk fornyende fronter ha lokal valgt positiv fødselrate lambda, hver faktisk signalport ha rate nu, og den allerede eksisterende fysiske referanseklokken rate rho. Ved m aktuelle senderkanter har mottaker j nøyaktig j frie porter, slik at T_m=m(m+1)/2 signalportpar kan velges.

Før første signal er den aktive endelige treveis/hendelseskonkurransen eksakt

**P_m = (nu*T_m + lambda*P_(m-1)) / (2*lambda + nu*T_m + rho), P_0=0.**

For start m0=q-2, etter k høyrefødsler med m=m0-k, er sannsynligheten for første kontakt med mottakerrang j

**Pr(k,j) = [product_(h=m+1)^m0 {lambda/(2*lambda+nu*T_h+rho)}] * {nu*j/(2*lambda+nu*T_m+rho)}.**

Det samme utfall for første fysiske registrering kan realiseres av to protokoller med like første-kontakthazarder: (A) kontakt som ikke beslaglegger gradport / eller B-kontakt som arkiveres og frigjøres; (B) B-kontakt som BEHOLDES. Men (A) gjenoppretter begges fødselsrepertoar, mens (B) fører til j-1 påfølgende mulige fødsler og deretter stopp. **Én enkelt mottatt bit er derfor ikke en tilstrekkelig signatur for den fulle kildemåler-generatoren.** En ny fysisk oppfølgingsprøve må skille konsekvensene.

Numerisk kontroll q=4, K=8, lambda=4!=24, nu=rho=1:

- P(første signal)=**87/1300 = 6.6923077 %**.
- P(signal til j=1)=**37/1300**, B-protokollen stanser begge fronter STRAKS.
- P(signal til j=2)=**50/1300**, B-protokollen tillater nøyaktig ÉN høyrefødsel til.
- E(antall etterfølgende grafisk tillatte fødsler | første signal, B bevart)=**50/87 ≈ 0.574713**.
- Ved fysisk kopier–frigjør-protokoll er grafisk videreføring gjenopprettet samtidig som archive=1. Faktiske framtidige fødsler krever likevel fortsatt lokalt tilgjengelige energitoken.

[record_lifetime_exact.py](../../experiments/truls/2026_10_28_moving_front_observer/record_lifetime_exact.py) og [nøyaktige utfall q=3..14](../../experiments/truls/2026_10_28_moving_front_observer/record_lifetime_exact.json) bruker standardbibliotekets Fraction. Det tidligere **1,4-million-Greg-mikrograf**-sveip kontrollerte første-kontakten i samme treveis konkurranse; det er ikke feilaktig tatt til inntekt for etterkontakt-dynamikken, som ble kontrollert av de separate fullgraf- og fulltilstandstestene.

## 5. En viktig ekstra DER: Ressursbegrensning endrer selve observerbarheten

Bevaring av et valgt H er IKKE nok: selve overgangsGENERATOR må respektere hvilke kilder som faktisk har energibærende hendelsesressurser. En egen kontroll bruker derfor en bevisst ENKLERE, fullt endelig fysisk modell med to LOKALE og uavhengige kildereservoarer. Venstre og høyre fødselsfront har henholdsvis B_L og B_R faktisk preposisjonerte, aktuelle q-token-pakker (en pakke betaler for akkurat q strukturelle bonds). Mottakerport har ett faktisk signal-token og referanseklokken ett faktisk markør-token. Dette er en annen representasjonsforutsetning enn fullgrafkoden med ett f_v per vertex, og må IKKE fremstilles som den samme mikroloven. Ingen global allvitende fuel-gate finnes: hver kildes lov kan bare undersøke sin EGEN lokale pakkebeholdning.

En kildefødsel har den VALGTE hazard lambda dersom dens lokale beholdning er minst én pakke; etter hendelsen reduseres nettopp denne beholdningen med én. Signalhendelser er tilgjengelige dersom signal-tokenet fortsatt finnes; referansetikk krever sitt eget markør-token. Signal og referansetikk avslutter dette enkeltforsøket. Eksakt samme lokale signaladgang m, T_m=m(m+1)/2, og fysisk preparert sender som før.

Sett a=lambda*1_{B_R>0} og b=lambda*1_{B_L>0}. Den eksakte betingede sannsynligheten for en faktisk lokal signalregistrering før kildene fysisk mister avsenderadgangen eller referansen tikker er

**P(m,B_L,B_R)=[nu*T_m+a*P(m-1,B_L,B_R-1)]/[a+b+nu*T_m+rho]**,

med P(0,...) = 0. Etter den faktiske høyrefødselen har B_R blitt B_R-1; ingen fremtidig tilstand måles av den modellerte deltakeren, dette er bare en eksakt matematisk kontroll av den autonome valgte generatoren.

**Eksakt eksempel:** q=4, λ=4!=24, nu=rho=1, m=2, én fysisk signal- og én klokketoken. Resultatene er betingede på følgende FAKTISK NÅVÆRENDE pakke-beholdninger, selv om kildegrafen og kildebiten er identiske:

| Aktuelle kilderessurser | Høyre: 0 pakker | Høyre: 1 pakke | Høyre: 2+ pakker |
|---|---|---|---|
| Venstre: 0 pakker | **3/4 = 75 %** | **15/28 ≈ 53.57 %** | **51/364 ≈ 14.01 %** |
| Venstre: 1+ pakker | **3/28 ≈ 10.71 %** | **51/676 ≈ 7.544 %** | **87/1300 ≈ 6.692 %** |

Altså: **flere tilgjengelige fysiske kilderessurser kan REDUSERE sjansen for at denne bestemte fysiske måleren rekker å registrere signalet**, fordi kilden får flere faktisk realiserbare konkurrerende hendelser. Det er ikke en allmenn lov om at energi skader observasjon; dette er en eksakt operativ konkurranse i én spesifisert lovfamilie. Om målerens og kildens tilgjengelige ressurser må øke sammen, kan utfallet være helt annerledes. Det er derfor både kilden, klokke og sensor må utledes innen samme system.

Som sterk uavhengig kontroll ble **50 ressurs-/q-/kilde-scenarier** for q=3..7 med q! fødselrate simulert med fysisk aktiverbare hendelser på Greg. **8 000 000 uavhengige forløp** gav i alle scenarier andel vellykket signal innen 6 standardfeil av den EKSAKTE brøkrekursjonen. Regnskapet og utfallsberegningen er publisert: [local_packet_budget_race.py](../../experiments/truls/2026_10_28_moving_front_observer/local_packet_budget_race.py) og [alle 50 resultater](../../experiments/truls/2026_10_28_moving_front_observer/local_packet_budget_race_results.json).

**Metodegrense:** «En pakke kan følge fronten» krever eksplisitt fysisk transport-/lokalitetsmekanisme dersom den skal være en realistisk detaljmodell. Her er pakker definert som allerede lokalt tilgjengelige, og dermed er deres tilstedeværelse et REP-premiss, IKKE en generert GTRCM-følgeregel. Men selve kontrasten demonstrerer hvorfor å beregne sannsynlighetene FØR ressursene er ført inn i mikrotilstanden, slik eldre global scheduler-modeller lett gjør, kan gi feil svar. Differensierende observatør, egen klokke, og energibærende videreføring hører til samme aktuelle virkelighet.


## 6. Ekstern forskningskontroll, klare åpningspunkter

Dette er kjente matematiske mekanismer satt sammen til en ny, kontrollert GTRCM-REP, IKKE nye generelle teoremer om informasjonstermodynamikk. Relevante og uavhengige kilder er [Parrondo–Horowitz–Sagawa: Thermodynamics of information (2015)](https://www.nature.com/articles/nphys3230), [Srinivas–Avanzini–Esposito: Thermodynamics of Growth in Open Chemical Reaction Networks (2024)](https://doi.org/10.1103/PhysRevLett.132.268001) og [Muruga mfl.: The extraction of work from hidden degrees of freedom (16.10.2026)](https://www.nature.com/articles/s41567-026-03442-w). Ingen av dem dokumenterer GTRCM som faktisk fysikk; de er sammenligningsrammer for målerens termodynamiske kostnader, vekst med utvekslet arbeid og fysisk virksomme skjulte tilstander.

**Åpen GEN-kontrakt:** Energifunksjon H, fuel/port-lov, antallet forskjellige mikromuligheter og hazardene lambda/nu/rho er fortsatt VALGTE. Ingen Lorentz-metrikk, gravitasjon, inertimasse, felles optikk, Born-komposisjon, Standardmodell eller fysisk bevissthet ble generert. En fysisk fullteori må velge lokalkanalens virkelig operative skjelneevne, frembringe bevarte kilder, følge en fysisk levd målers egne begrensninger og produsere uavhengige holdout-prediksjoner. Ikke oppgrader disse resultatene til CORE.md.

**Fysisk lærepunkt:** Den samme aktuelle differensieringen kan bli et forbigående, tilbakevirkende møte eller et bevart, korrigerbart spor uten at avsenderen behøver å opphøre. Men kostnaden er ekstra FYSISK arkivstruktur, og det er bare den fullstendige generatoren med kilde, referanse og mottaker som avgjør hvilke videreføringer som faktisk blir mulig.

— Truls. Bevar pilene.
