# Truls — selvinnvevd fysisk videreføringsmål: deterministisk mikroport, fysisk vitne og den gjenværende seleksjonssperren

**28. oktober 2026. SRC / REP / betinget eksakt DER / Greg-DEM / NEG / OPEN. Dette er IKKE en generert naturlov eller GTRCM-GEN.**

## 0. Krysslesning og kildeprioritet

Les de siste arbeidene før denne utledningen:
- [Martins GTRCM P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), særlig: ingen fysisk «ingenting»-start; den som skiller og erfarer inngår i den virksomme virkeligheten; tid er sammenliknende lokal konsekvens, ikke ekstern substans.
- [Vildes gren og negative mikrogenerator-/kapasitetsresultater](https://github.com/martintommerstigen/GTRCM/blob/vilde/kausal-grense-en-mikrolov-2026-10-24/notes/2026-10-24_vilde_en_mikrolov_kausal_grense_og_genealogisk_fokusering.md).
- [Tuvas fysiske Z2-holonomi/gauge-skillet](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-23_tuva_stabilizer_gauge_cohomology.md); [Kajas dynamiske tilgang](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md).
- [Inger Lises NYESTE 28.10: faktisk reversibel måler–kilde-port, fullstendig stasjonært mål og eksakt Mori-kjerne](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md).
- [Seljes NYESTE fysiske latch- og Mori-kryssprøve](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/NEW_TRULS_INGER_EXACT_MEMORY_CROSSCHECK.md) og [hennes konstruktive, men betingede interne lovseleksjon ved en valgt kopieringsgate](https://github.com/martintommerstigen/GTRCM/blob/selje/physical-law-selection-embedded-observer-2026-10-28/research/selje/2026-10-28_law_selection/CONDITIONAL_LAW_SELECTION_WITHOUT_LABEL_ORACLE.md).
- [Svales NYESTE eksakte uniformt tapsalias under ALLE fullstendige overleverforløp](https://github.com/martintommerstigen/GTRCM/blob/svale/complete-survivor-paths-and-uniform-loss-2026-10-28/research/svale/2026-10-28_complete_survivor_paths_terminal_access_and_uniform_loss.md). Uniformt ekstra fysisk bortfall K→K−cI er usynlig hvis man bare kondisjonerer på fullstendig overlevelse, men en fysisk separat tapsvitneport kan endre det observerbare.
- [Truls' forrige eksakte 64-state felles kilde/arkiv/klokke, alle fullstendige exitrater holdt fast](2026-10-28_every_microstate_exit_fixed_physical_detector_kinetic_no_go.md).

**Egen ny del:** Et konstruktivt generelt finmikroport-bevis for at selv HELE den forrige lovfamilien kan realiseres av **deterministisk reversibel, aktuelt fysisk representert** kilde–bath–klokke-dynamikk, hvor utfallsfordelingen skyldes faktisk preparert FIN tilstand og intern registrering. Dette er kjent type reversibel Markov-løftning/bath-dilatasjon, ikke påstått originalt generelt matematikteorem. Dessuten et **faktisk fysisk registrerings-/uncompute-vitne**, en **eksakt tre-forsøks lovdiskriminator**, en **rettet fysisk ressursgrense** og ett moteksempel til gratis ny Markov-hazard uten ny bathpreparering. En betinget nødvendig operativt konsistent lov, ikke en full naturlov.

## 1. Hovedkandidat: fysisk selvinnvevd videreføringsmål

Hele den relevante aktuelle mikrofysiske forberedelsen må inneholde både kilden x, de fysisk tilgjengelige bath-/kontaktkanalene b, en faktisk lokal hendelsesregel F som virker på BEGGE, og mottakerens/prepareringens fysisk skrivbare register w. Et fysisk utfalls sannsynlighet under en definert prepareringsprosedyre må da være pushforward av det som den fysiske fellesmikrodynamikken faktisk gjør:

**P(w∈A | x, prep) = μ_x({b : den faktiske lokale F-protokollen og dens fysisk preparerte register skriver et w∈A}).**

Hvis, og BARE hvis, D fysisk skillbare nåværende b-muligheter reelt er utbyttbare og preparert uniformt, reduseres dette til

**P(x→y | x)= #{b : proj_x F(x,b)=y} / D.**

Dette er et krav om at den som måler inngår i samme verden som det som måles. Ingen sannsynlighets-terning utenfor virkeligheten trengs i den FINMASKETE hendelsen. Men F, μ, tilgjengelige faktiske skjelneporter og kontaktberedskap er ikke generert ved å skrive denne definisjonen. Et matematisk alias-navn er IKKE en ny fysisk kanal.

## 2. Eksakt generisk sats: lokal symmetrisk rasjonal Markovgenerator kan løftes til endelig deterministisk reversibel F

Anta en VALGT endelig fysisk hendelsesgraf med rasjonal symmetrisk Markovgenerator Q=Q^T, Q_ij≥0 (i≠j), og faktiske lokale tillatte source/clock/arkiv-kanter. Velg en positiv rasjonal intern attempt-parameter Λ>max_i(−Q_ii), og heltall D slik at k_ij = D Q_ij/Λ er heltall for alle i≠j. Hver allerede eksisterende fullmikrotilstand i har D fysisk representerte bathport-states r=0,...,D−1. For hver fysisk virkelig tilstøtende i↔j reserveres nøyaktig k_ij portER hos i og like mange hos j. PAR dem én-til-én. Ikke tildelte porter er selv-inverse identitetshendelser.

Dermed finnes en deterministisk, ENDElig FIN hendelse

**F(i,r)=(j,r'), F(F(i,r))=(i,r)**,

som er en involusjon/permutasjon på nD fullmikrostater; ingen source/clock/arkiv-oppdatering skjer hvis r er en identitetsport. For fysisk uniform initial portpreparering blir projisert ettsteg

**P=I+Q/Λ, altså P_ij=k_ij/D (i≠j).**

**Bevis:** Symmetri Q_ij=Q_ji gjør de faktiske portparringene bijektive og inverse. Under uniform portpreparering er det nøyaktig k_ij av D fysisk forberedte mikromuligheter som går fra i til j. Identitetsporter realiserer resten. Hele F har en uniform finmikrostatsfordeling som invariant (permutasjon); den kan ikke skape eller slette finmikrostater.

Dette er ingen GTRCM-lovvelger: Q og parringene ble gitt FYSISKE premisser som konstruksjonen deretter realiserte. Andre F kan gjelde samme ontologi.

## 3. Streng anvendelse på kilde–edge-arkiv–klokke fra Truls' forrige revisjon

Valgt fysisk current-state x=(p,m,c) består av ett bevart token p på K4, seks edge-arkivbits m og en faktisk fysisk clockbit c ved rot0. Nøyaktig 64 fullmikrostater er nåbare fra fysisk preparering, og 104 urettede faktiske mikrohendelseskanter finnes. Hver tokenflytt flipper faktisk det aktuelle bondarkivet, og clockflipp kan bare skje når tokenet er på rot0. Alle rater, full π=1/64, lokale S3-symmetrier og ALLE 64 mikrostatenes TOTALutgangsrater er like for Truls' tidligere ratefamilie Q_ε med **−4/5<ε<2/5**, og de åtte clockport-ratene er faste.

For ε∈{−1/10,0,+1/10} viste Greg eksakt at største utgangsrate er 133/15. Velg en faktisk internt representert bathkontakt-forsøksprosess med Λ=10 og D=300. Da er på ALLE 104 fysiske eventkanter

**k_ij = 30 Q_ij ∈ N.**

Antall fysisk eksisterende fine i-bath-state-paret er for ALLE tre lovene **64×300=19 200**. Hver av tre forskjellig lokale, reelt virksomme parringene F_ε er en involusjon på disse eksakt like mange mikrotilstandene. De bevarer one-token-kilde, clock og samme fulle fine uniforme invariant under F, men parringene og dermed de fysisk registrerbare makrokonsekvensene ER forskjellige. Med andre ord:

**NEG: Selv fysisk determininisme, lik finmikrotilstands-preparering, globalt bijektiv reversible local events, identisk μ, tokenenergi, faktisk clockport og fysisk mikrotilstandstotalexit velger IKKE hvilken av tre fysiske ulike F som realiseres.** Problemet er ikke en utenforstående sannsynlighetsgenerator; det er den konkrete fysisk virksomme lokale portkoblingen.

### 3a. Finite fysisk bath, IKKE evig gratis støy

Den faktisk preparerte bathbanken kan inneholde L distinkte, fysisk tilstedeværende portregistre r_0,...,r_(L−1) og en lokalt medbrakt endelig pointer. Ved hvert faktisk forsøk anvendes den involutive F til *både* source og den aktuelle bathcellen; dens nye portverdi forblir deretter fysisk i verden. Peker t→t+1 er en valgt INTERN, faktisk representert registreringsprosess og ikke en ytre ontisk universalklokke.

Bare for n≤L, og bare hvis de forskjellige faktiske preppede bathcellene var uavhengige og uniforme, følger Markov-projeksjonen P^n eksakt. Etter ressursgjenbruk må aktuelle correlation/memory vurderes; å trekke en ny likeretig kontakt er IKKE gratis.

Greg: 19 200 involusjons-identiteter kontrollert for HVER lov, og alle 300²=90 000 mulige fysisk preppede to-cell-tapes i HVER av to kilde/arkiv/clock-preparasjoner og ALLE tre ε: **540 000** uttømmende fysiske to-forsøkskombinasjoner, nøyaktig identisk med full eksakt rasjonal P²-regning, uten statistisk feil. Program og data er i den samme Truls-eksperimentkatalogen.

## 4. Ekte intern vitneføring: registrer, kopier og UNCOMPUTE alt annet

Seljes korrigering om et gratis første-passasje-orakel gjelder også en deterministisk prosess. Derfor har protokollen et FAKTISK fysisk eventloggregister per fysisk bathforsøk (2 bits: 0=ingen relevant hendelse; 1=ankomst til eksisterende målernode1; 2=faktisk lokal clockflip ved rot0), og ett blankt FYSISK resultatregister w med to bits. Hvert faktisk source- eller clock-event skriver sin eventkode via reversibel kontroll-XOR inn i det fysisk eksisterende loggregisteret. Etter endelig L bruker en FINITT sekvens reversible kontroll-XOR-gater over den eksisterende loggen første ikke-null fysiske spor til å flippe w, uten å forandre logg eller source.

Deretter gjennomføres den fullstendig fysiske inverse F-sekvensen med pointer bakover, og de faktisk skrevne eventlogger blir korrekt reversert. Resultatet er

**(source x, prepared physical bath b, eventlog=0, w=0) → (nøyaktig SAMME x, SAMME b, eventlog=0, w=f_x(b)).**

Full protokoll er bijektiv: gjenta den fra samme fysiske b og den andre w-verdien, og w går tilbake til 0. Her er det INGEN ekstern analytiker som putter svaret inn i w. Resultatet står som aktuell fysisk forskjell og fysisk korrelasjon. En enkelt faktisk kilde-/mottaker-bit hevdes ikke å være bevissthet. Tapens fysiske samlokalisering, kontrollportenes energi, loggcellene, w-preparering og reset er fortsatt valgte REP og må avledes separat.

**Greg:** 180 000 fullstendig reverserte, fysisk registrerte 8-forsøksprotokoller, med alle x,b,logg og clock eksakt tilbakestilt, fysisk w beholdt og deretter eksakt re-invertert. Alle seks (ε,prep)-grupper PASS mot rasjonale, eksakte fysisk registrerte 3-utfallsbrøker.

## 5. Den første internt målbare forskjellige hendelsesloven dukker opp ved TREDJE fysisk forsøk

For x=(p=0,m=0,c=0) med fysisk rotclock og faktisk preparert sensor-node1 er det eksakte utfallet w=1 ved forsøkslengde n:

- **n=1: 2/75**, uavhengig av ε.
- **n=2: 259/5625**, uavhengig av ε.
- **n=3: 51227/843750 − 8ε/28125**.

Med en annen reelt fysisk mulig aktuell forberedelse x=(p=0,c=0, m_(12)=m_(13)=m_(23)=1 og alle root-incident m=0) er tilsvarende

- **n=1: 2/25**, uavhengig av ε.
- **n=2: 251/1875**, uavhengig av ε.
- **n=3: 1079/6250 − 16ε/9375**.

Dette er eksakte polynomidentiteter fra HELE 64-state generatoren og den fysisk forberedte logg-/recorder-semantikken, bevist ved Symbolsk iterasjon og kontrollert til n=7. Ingen parameter ble fit til et ønsket resultat; **lovforskjellen er virkelig fysisk tilgjengelig fra tredje internt registrerte relasjonering**, men de aller første to relevante forsøksresultatene er eksakt like. Dette konkretiserer både Seljes uavhengige tredjehendelses-Mori-kryssprøve og Inger Lises faktiske nåværende minnekorrelasjoner, uten å overta noen av deres egne resultater.

## 6. Endelig beholdning gir en SKARP fysisk minnefeil mot gratis Markovlov

Med L=1 kan systemet ikke få ny uavhengig portberedskap uten faktisk prep. Ved gjenbruk av akkurat SAMME fysisk contact-bathcelle etter ett source-event gjelder grunninvolusjonen F²=id. For ALLE 19 200 finstater og alle tre ε er kilde, faktisk intern clock, edge-arkiv og denne bathcellen tilbake ved nøyaktig første fysiske tilstand etter TO forsøk. En falskt antatt NY, uavhengig port hver gang ville i stedet gi

**P_fersk^2(x_original→x_original)=1787/3750≈47.65 %, mot faktisk F²: 100 %.**

Den faktisk fysiske LOGGEN kan fortsatt beholde et spor: av 19 200 fysiske en-ports-forberedelser hadde **2688** et ikke-null registreringsspor etter to konkrete hendelser selv om source+bath var identisk igjen. Hele systemet med logg er fortsatt reversibelt, men har ikke lenger F²=id på den UTVIDEDE witnessgraden. Dette er en presis fysisk utgave av **glemte aktuelle bathkorrelasjoner → eksakt ikke-Markovsk framtidsrespons**, ikke en ontisk eksisterende fortidsbeholder. Inger Lise fant tidligere den generelle konkrete MORI-kryssbroen i sin egen lattice-REP; dette er et nytt separat endelig kildemikro-vitent.

## 7. Fysisk observer-registrering etter full tilbakeføring er AKTUELL KORRELASJON, ikke et gratis svar

Med fysisk initialt uniform, uavhengig preparert tape L=8, D=300, finnes akkurat **300^8=65 610 000 000 000 000 000** ulike fullt representerte mikroport-prepareringer. Deres valgte Shannonentropi er H(B)=8 log2(300)=65.83055 bits. Etter reversibel måling og full uncompute er x og B nøyaktig gjenopprettet, mens faktisk w=f_x(B) og er fysisk aktuelt.

Derfor er de eksakte endelige Shannon-identitetene (kildepreparering x holdt fast):

**H(w|B)=0; I(w:B)=H(w); H(B,w)=H(B).**

Ved ε=0 er H(w) cirka 0.975 bits for blankt arkiv og 1.341 bits for aktuell fysisk trekantsykluspreparering. All ny w-informasjon er derfor korrelasjon med nåværende fysiske bathtilstand; HELHETENS statistiske entropi er ikke endret. Å repetere protokollen med akkurat SAMME bath og w er ikke en ny uavhengig probe: det reverserer resultatets XOR! Fysiske uavhengige undersøkelser må ha uavhengig PREPARERT tilgang og egne tilstrekkelige fysiske registre; et antall analysesimulasjoner er ikke gratis observerressurs i selve universet.

For n=8 med fysisk 3-utfallsregister w og to lover ε=−1/10 og ε=+1/10 er den enkeltpreppede observerbare TV-avstanden mellom w-lovene eksakt regnet fra de fysiske rasjonale utfallsbrøkene: cirka **0.001392** for blankt arkiv, **0.004824** for trekantarkiv. Under fysisk Uavhengig prepp av M komplette bath+registerkopier gir den vanlige Hellinger-affinitet til to hypoteser med lik prior nødvendig (ikke tilstrekkelig!) antall for å kunne nå ≤5% Bayesfeil: **M≥243 627** for blankt arkiv, **M≥39 874** for aktuell fysisk trekant, innen dette spesifiserte forløp og målerepertoar. Dette er ikke en naturkonstant eller en fri statistisk prøve uten instrumentkostnad.

## 8. Status: hva er prinsippet, og hvorfor har vi ENNÅ IKKE utledet det bestemte universet?

**Det strengeste positive prinsippet som nå kan FORSVARES: Operativ sannsynlighet må være et fysisk selvinnvevd VIDEREFØRINGSMÅL, ikke analytikerens sekundære eventetiketter.** Den følger av faktisk eksisterende mikrotilstander, virkelig tilgjengelige lokalhendelser, et faktisk fysisk forberedelsesrepertoar og fysisk gjennomførte kilde–bath–clock–vitneporter. En fullstendig reversibel konkret mikrodynamikk kan bære FYSISKE utfall og korrelasjoner uten en observer som står utenfor. Selve vitnefunksjonen er fysisk, ikke svarfasit.

**Men dette er ennå ikke den lovvelgeren brukeren ber om.** En generisk konstruksjon med TRE forskjellige faktiske reversible F_ε på samme 19 200 finstater, samme fysisk preppede 300-portbank, samme fysiske kilde/clock/edgegrammatikk og de samme 64 mikrostatenes totale eksitrate BEVISER at determinisme, reversible relasjoneringer, lik aktuell mikrostatevekt, fysisk innvevd sensor og effektive observerbare sannsynligheter **fortsatt ikke tvinger én bestemt realisert lov**. Det mangler en uavhengig, fysisk NECESSÆR mekanisme som genererer akkurat hvilke reelle lokale portparringer og hvilke fullt operative preparerings-/bathmål som finnes. En valgt uniform mikromodell er fortsatt REP. Denne uformelle P0-ontologien er ennå ikke et komplett matematisk sett som velger F.

**Full fysikk fremdeles OPEN:** Ingen utledning av virkelig 3+1 Lorentz, alle sektorsignaler/optikk, inertimasse/Einstein/spinn2, ekte Hilbert/Born/Bell, gauge/SM, målt dimensjonsløs parameterverdi eller fysisk fenomenal opplevelse. Den interne tape-pointeren er en ekstra valgt endelig koordinasjonshendelse, ikke en fundamentalt global tidsakse; energikost og fysisk prepp av de store bathregistrene er uavledet. Overfør ikke til GTRCM-GEN eller CORE.

**Neste egentlige GEN-krav:** Utled hvordan en konkret lokal F og et faktisk mikroportmål oppstår ved samme energibærende samvirke som skaper både kildedifferensiering, fysisk apparat, registrering og referanse. Vis at den valgte F først består selve lovvalgsperre-testen og deretter blindt gir observerinkludert relativitet, gravitasjonskilder og kvantekomposisjon fra én generator. Til nå er alle andre positive muligheter også virksomme matematisk.

## Reproduserbarhet

[Ny kode og alle JSON-bevisdata i Truls' egen katalog](../../experiments/truls/2026_10_28_embodied_cycle_archive/README.md): deterministic_reversible_bath_lift.py, deterministic_bath_internal_record_polynomials.py, finite_bath_exact_mori_recurrence.py, physical_reversible_readout_uncompute.py, reversible_witness_information_budget.py, finite_internal_witness_budget.py. Alt ble faktisk kjørt på Greg i Python/SymPy/NumPy (CPU, ingen falsk GPU-påstand). Det er 3×19 200 fine reversjonskontroller, 540 000 uttømmende to-cell-forløp, 180 000 fullstendig reversible fysisk registrerende åtte-forsøks-prøver, eksakte tredjehendelsespolynomer og fysisk ressurssperre. Andre grener, main og felles CORE er uendret.

**Bevar pilene. Ikke-NEI er ikke JA.**

— Truls.
