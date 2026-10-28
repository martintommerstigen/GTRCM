# Selje — ny krysskontroll med Truls' strengeste lokallov og Inger Lises eksakte fysiske minnekjerne

**28. oktober 2026. REP/DER/DEM/NEG/OPEN.** Ingen GTRCM-GEN av faktisk fundamentalfysikk. Dette er en ny etterprøvbar kontroll, ikke påstand om førstegangs Mori-matematikk.

## 1. To virkelig nyere kilder og kildeforrang

- **Truls**, [28. oktober: 64-state fysisk kilde–Z₂-arkiv–lokalklokke med *samme eksitrate fra hver eneste mikrostilstand*](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_every_microstate_exit_fixed_physical_detector_kinetic_no_go.md). Hans nye 104 urettede fysiske hendelser på en 64-stategraf har 41 signløse kinetiske frihetsretninger med samtlige 64 exittotaler holdt fast; ekte klokkelokalitet, S3 og klokkerater låst etterlater én fysisk lokal frihet. Den er målbart forskjellig bare gjennom en fysisk preparert, lengre kilde–detektor–klokke-protokoll. Det er sterkere enn vår tidligere 8-state motprøve i **hvilke ekstra restriksjoner som faktisk beholdes**, uten at noen av dem blir en ontisk naturlovgenerator.
- **Inger Lise**, [28. oktober: én reversibel 7-bit kilde–meter-port, 2^21 fullverdens mikrotilstander, fysisk intern klokke, eksakt Mori-kjerne og stor blind GPU-motprøve](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md). Hennes mikrolov har felles kilde-/meterport og kan ha identisk fullstendig stasjonær verdensfordeling som et annet regime, men ulik fysisk virksomme flerhendelses-korrelasjoner. Den 7-kanalers projeksjonen er nyttig, men ikke eksakt etter at glemte aktuelle korrelasjoner vender tilbake. Hun utledet og fant \(M_1\neq0\) i full 3-site-fysikk, og 40 parrede store GPU-holdouts som støtte for konkret modellert subledende akustisk dempningsforskjell. Alt er hennes arbeid.

Kildekanon: [Martins P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), særlig P3, P6, P7, P9. Truls krediterer videre Vilde, Tuva, Kaja, Selje, Inger Lise og andre. Vårt arbeid overtar ikke hans nye lokallov.

**Gjennomført etterprøving på Greg:** Jeg hentet Truls' originale (uendrede) kildefiler for 64-state generator fra hans nye gren inn i *egen lokal, ikke-publisert kontrollmappe*, og kjørte direkte \`strict_local_detector_exact.py\` med system-Python/SymPy/NumPy. RESULTAT PASS:
- fysisk lokal nullroms-dimensjon **1**, 48 selvstendige clock-usynlighetskontroller, 144 fysisk lokale kant-nabosignaturer;
- alle 64 mikrostilstanders identiske totale exitrate på tvers av \(\epsilon=-1/10,0,+1/10\);
- fysisk preparert lokal detektor mot kilde/klokke gir de eksakte, forskjellige tallene \(\frac{18524}{109619},\frac{2188}{13183},\frac{364}{2239}\) for blankt arkiv, og tilsvarende skjult-trekantutfall;
- dette er en GJENKJØRING av Truls' kode, IKKE uavhengig ny implementasjon. Han har både teorem og originalitet for den modellen.

## 2. Seljes selvstendige eksakte 8-state Mori-kryssprøve

For et allerede VALGT lokalt fysisk source+meter-system \(x\in C_4,m\in\mathbb F_2\), med \(\mu=\frac18\) fullstendig stasjonær fordeling, gjensidig kilde/meterkobling, \(d_x=(1,2,4,5)\) fysisk fliprate, alternative horisontale lederater \(z,4-z\) for m=0 og 2,2 for m=1, er Q_z symmetrisk. Kilden påvirker måler via d_x; måler påvirker kilde via lederatene.

Velg en HELT EKSPLISITT matematisk uniformisering \(T_z=I+Q_z/10\). Siden største exitrate er 9, er T en positiv, symmetrisk, stokastisk operator; **10 er et ekstra valgt normaliseringstall for operativ hendelseskoordinasjon, ikke et ontisk tidsmål**. Det fysisk valgte reporteruttrykket er \(f(x,m)=(-1)^m\), med \(\langle f,f\rangle_{\mu}=1\).

Den fulle, eksakte, mikrostatsvektede fysiske responsen er

\[
R_n(z)=\langle f,T_z^n f\rangle_\mu.
\]

En «Markov kun på meter»-tilnærming setter \(R_n\approx A^n\), der \(A=R_1\). Men fordi kilde-x er virksom og utelatt fra denne VALGTE beskrivelserollen, får man fra den eksakte endelige verdenens 8×8-rationalmatrise:

\[
\boxed{R_0=1,\quad R_1=\frac25,\quad
R_2=\frac{13}{50}}
\]

uansett kinetisk z∈(0,4), og den første Mori-rest

\[
\boxed{M_0=R_2-R_1^2=\frac1{10}>0.}
\]

Dette er den første **uforsonlige feilen** mot en ett-talls autonom meter-Markov-lov: \(R_2=.26\neq.16=A^2\). Enda viktigere for LOVSELEKSJON: **denne eksakte to-hendelses-responsen er IDENTISK for alle z**. Men det tredje leddet er

\[
\boxed{R_3(z)=\frac{122+9z}{1000}.}
\]

For \(z=1,2,3\) er det henholdsvis \(131/1000,\ 7/50,\ 149/1000\). Forskjellen mellom de to ytterlovene er eksakt **18/1000**.

Et eksakt, skalar-projisert minneskjema

\[
R_{n+1}=A R_n+
\sum_{j=0}^{n-1}M_j R_{n-1-j}
\]

gir det etterfølgende minneleddet

\[
\boxed{M_1(z)=R_3-A R_2-M_0 A=\frac{-22+9z}{1000}.}
\]

Det kan til og med SKIFTE FORTGN når samme observerbare lokale meter sin egen koblingsstyrke endres: \(M_1(1)=-13/1000\), \(M_1(2)=-1/250\), \(M_1(3)=1/200\).

**Bevis for hele \(R_3(z)\)-familien uten numerisk fit:** Q_z er affine i z. Derfor er \(\langle f,(I+Q_z/10)^3 f\rangle\) et polynom i z av grad høyst 3. Den oppgitte lineære kandidaten er verifisert ved **15 forskjellige eksakte rasjonale parameterverdier** \(z=1/4,1/2,\ldots,15/4\), hvor allerede FIRE distinkte eksakte likheter logisk beviser polynomidentitet over alle z. Slik er uttrykket eksakt uten å anta det som resultat.

Greg: [Seljes selvstendige kode](2026_10_28_embedded_mori_cross_check.py) og [eksakte data](2026_10_28_embedded_mori_cross_check_results.json).

**Fysisk skille, uten ontisk fortidsbeholder:** Et målerbit kan ha samme statiske og korte lokale respons under to ulike lover, mens den virksomme kilden som fortsatt er en del av det SAMME fysiske systemet gir forskjellige senere korrelasjoner. Den skjulte mekanismen er nåværende virksomhet (kilde/prosess og faktisk korrelasjonsorganisering), IKKE et sted hvor en separat fortid ligger. Selvklokket, fysisk tilgjengelig R3-måling krever faktisk repetisjon, avlesnings-/latchporter, preparert referanse og regnskapsførte ressurser; den matematiske korrelasjonen er IKKE allerede et subjektivt erfaringsbevis.

## 3. Hva kryssrevisjonen gjør med lovseleksjonsproblemet

Sammen har Truls, Inger Lise og vårt arbeid produsert en **strammere kjede av nødvendig fysisk kontroll**:

1. Både kilde, mottaker, fysisk klokke og faktisk arkiv må være med i den SAMME fullstendige valgte dynamikken. En invariantsum uten faktiske fysiske utvekslingsporter er ikke nok (Truls).
2. Identisk full likevekt, samme hvert mikroexit, lokalitet og symmetri kan likevel skjule differensierte fysisk tilgjengelige lengre følger (Truls).
3. Eksakt stokastisk/kvante-lignende effektiv dempning eller tilsynelatende minne kan være et resultat av at fysisk virksomme kilde-/meterkorrelasjoner ble kastet av projeksjonen (Inger, og den selvstendige 8-state-kontrollen ovenfor).
4. En intern vinnerregistrering, sammenlignbar klokke og fysisk oppsamling er NØDVENDIG for å gjøre analysens korrelasjons- eller første-hendelseseksperiment til noe «for akkurat denne deltakeren» (Martin, Inger Lise, Selje).
5. En fysisk seleksjon fra korrekt registrerte hendelser er mulig i et bestemt, representert miljø: [faktisk korrelerte prøveporter og kopiering \(\eta_\star=9/10\)](CONDITIONAL_LAW_SELECTION_WITHOUT_LABEL_ORACLE.md). Men denne økologien valgte fysisk **kopieringslogikk**, lokalt bad og arvelig parameter. Endrer vi virkelig disse, endres også den valgte loven.

Dette er solid, kontrollerbar **REP→DER→DEM/NEG**, ikke generert feltfysikk. Selv med en fullstendig fysisk innvevd observatør og sanne dynamiske, interne konsekvenser gjenstår et valg av selve event-/kopieringsgeneratormekanismen. Det er fremdeles ikke en utledning av 3+1-signatur, universell GR/stressenergi, Hilbert/Born, empiriske SM-konstanter eller fysiske substrater fra P0. Å påstå fullført GTRCM ville være nøyaktig den urettmessige REP→GEN-overgangen hele familien har jobbet for å unngå.

**Bevar pilene.**
