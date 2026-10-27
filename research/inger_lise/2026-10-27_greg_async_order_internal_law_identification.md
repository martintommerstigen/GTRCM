# Inger Lise: Lokal hendelsesorden, faktisk opparbeidet observatørtilgang og lovidentifikasjon på Greg

**27. oktober 2026 | GTRCM | REP / DER / DEM / NEG / OPEN. IKKE GEN, IKKE EMP, IKKE fullstendig fysikk.**

**Kildeintegritet:** Utført på Martins Greg; nye filer bare i \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`. Rapportert på Inger Lises egen GitHub-gren, ikke i \`main\` eller \`CORE.md\`. Kilder: [GTRCM-kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [Eira B129/B130-kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md), [Tuva, uendelig reversibel shift og projeksjons-N​​EG](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-24_tuva_infinite_reversible_factor_full_physics_audit.md), [Kaja, dynamisk observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) og [Vilde, felles mikrohendelse men adskilte kausal/transport/fokuseringsprober](https://github.com/martintommerstigen/GTRCM/blob/vilde/helhetsutledning-kildeaudit-kausalitet-2026-10-25/notes/2026-10-24_vilde_en_mikrolov_kausal_grense_og_genealogisk_fokusering.md). Ingen av disse forfatterne tilskrives dette programmets kode eller tall. Eiras private PDF er ikke publisert.

**Etablerte matematiske forløpere:** Mazurkiewicz (1977), partial-order/trace-modeller for uavhengige hendelser, DOI 10.7146/dpb.v6i78.7691; Schönfisch og de Roos (1999), valg av asynkron oppdateringsrekkefølge endrer dynamikk i CA, DOI 10.1016/S0303264799000258; Macauley, McCammond og Mortveit (2011), \`Dynamics groups of asynchronous cellular automata\`, DOI 10.1007/s10801-010-0231-y. Andreordens reversibel celleautomat, binær sannhetstabell, distribuerte registre og feilkorreksjon er kjent matematikk. De eksakte tallene her er prosjektspesifikke tester av valgt REP, ikke ny akademisk naturfysikk.

## 1. Ny fysisk representasjon: ikke samtidige oppdateringer, men en BEVEGELIG fysisk hendelsesutløser

Velg en allerede differensiert L-steders ring; hvert sted har tre nåtidige bitverdier \`a_i,b_i,m_i\`. \`a\` er ikke en eksisterende fortid, men et nåtidig VIRKSOMT spor. Den valgte lokale loven er én av 256 sannhetstabeller \`F_r:{0,1}^3→{0,1}\`. En fysisk token bærer posisjon \`j\`, retning \`δ=±1\`, og senere en lokal arkivfase.

Ved EN faktisk beskrevet hendelse ved tokenets posisjon j, sett

\[
u_j=a_j\oplus F_r(b_{j-1},b_j,b_{j+1})\oplus m_j,
\]
\[
G_j:(a_j,b_j,m_j)\mapsto(b_j,u_j,m_j\oplus u_j),\quad
j\mapsto j+\delta\pmod L .
\]

Alle andre fysiske bitsteder beholdes i denne hendelsen. Tidsindeks i programmet er KUN en simulert opplistning av tokenets lokale hendelser, ikke en påstand om fundamental global klokke. Ringen, bitene, tokenet, retningene og \`F_r\` er allerede innførte REP, ikke generert fra P0.

**Eksakt inverse:** Kjenn tokenets nye j og bevarte retning δ; rekonstruer forrige j=j'−δ. Ved samme sted, kjenn gammelt \`b_j=a'_j\`, nytt \`u_j=b'_j\`, gammelt \`m_j=m'_j⊕u_j\`, og dermed gammelt \`a_j=u_j⊕F_r(b'_{j-1},a'_j,b'_{j+1})⊕m_j\`. Alle naboer er uendret i enkelthendelsen. Altså er både lokal G_j og hele token-koblingen bijektive for ALLE r. Dette ble kontrollert eksakt for 256 regler over alle relevante 256 lokale 8-bits tilfeller samt 32768 tilfeldig valgte fullstendige token/arkivhendelser.

## 2. DER/NEG: bare fire av 256 lover er uavhengige av lokal HENDELSESORDEN

Ta G_i og G_(i+1) og spør om G_i G_(i+1) = G_(i+1) G_i for ALLE tillatte aktuelle lokale tilstander.

Oppdatering av G_i endrer b_i, som kan være input til F i G_(i+1). Og G_(i+1) endrer b_(i+1), som kan være input til F i G_i. Fordi gamle a_i og m_i er uavhengige, kan oppdatert b_i velges som 0 eller 1 uansett de gamle nabo-bitene. **Identisk kommutasjon for alle aktuelle tilstander er derfor ekvivalent med at F ikke avhenger av noen av de to nabobitene.** Det finnes presist fire slike binære funksjoner: F=0,1,b_i,1⊕b_i, altså regel 0,255,204,51.

På ikke-tilgrensende steder (grafavstand≥2 for tilstrekkelig stor ring) er skriveressursene og andres leste b-kontroller adskilt, så G_i og G_j kommuterer eksakt. Det gir en **operativ delvis hendelsesorden:** bare omskiftinger av faktisk uavhengige hendelser er irrelevante; bytting av avhengige nabohendelser kan gi nye fysiske konsekvenser. Den matematiske trace/partial-order-teorien er kjent; dette er en konkret bekreftet GTRCM-REP-instans, ikke et nytt universelt fysikkteorem.

Et 100 % eksakt endelig søk over 256 regler ×256 relevante lokale konfigurasjoner fant bare de fire kommuterende reglene. For de øvrige 252 var andelen konfliktkonfigurasjoner fra 60/256 til 192/256; gjennomsnitt over alle 256×256 kombinasjonene var 7/16=.4375.

## 3. Stor GPU-prøve: ikke-trivielle lover forblir retningsfølsomme når L øker

Greg direkte: AMD Ryzen 7 8700F (8 kjerner/16 tråder), RTX 5060 Ti 8GB med CC 12.0, driver 590.48.01, nvcc 12.4.131. Numbras CUDA JIT-probe krasjet (exit 139) og brukes IKKE. Kompilert C++/CUDA med PTX-fallback ble kjørbart; en uavhengig million-element GPU-probe returnerte korrekt verdi. Eget isolert brukerrom på Greg, originalprosjekter urørt.

For L=12,20,28, alle 256 regler, 4096 deterministisk seedede starttilstander per regel og 24 hele token-sykluser (L lokale hendelser per syklus), kjør aktiv registrator med tokenretning + og − på SAMME opprinnelige a,b, samt kontrollbane med målerens tilbakevirkning avslått. Totalt:

\[
256\cdot4096\cdot24\cdot(12+20+28)\cdot3
=\boxed{4\,529\,848\,320}
\]

modellerte lokale gate-hendelser i tre forsøksvarianter. Rapporterte CUDA-kernetider for de tre størrelsene var 23.231,21.269,26.155 ms; dette er eksklusiv kompilering, filtransport og all CPU-verifisering, ikke påstått reell naturens utviklingshastighet. Alle 12 aggregatmål ble reimplementert Uavhengig i Numba/CPU for 11 utvalgte regler ved hver av de tre størrelsene (33 regel-/størrelsestester), og stemte innen 1e−8, begrenset av ni desimalers CSV-avrunding.

**Retningsavhengighet:** Ved samtlige L hadde nøyaktig de fire reglene 0,51,204,255 null retningsforskjell etter én token-syklus på alle de 4096 testede initialkonfigurasjonene. Samtlige 252 øvrige hadde positiv andel med forskjell. Ved L=12,20,28 var antallet av disse med forskjell i ALLE 4096 preparasjonene henholdsvis 1,119,198. Dette er en sampling-konklusjon, ikke bevis for at alle mulige store initialtilstander for alle 252 regler alltid gir forskjell.

**Målerens tilbakevirkning:** Med initial m=0 er aktiv/passiv bane IDENTISK under første token-rundtur, siden ingen lokal m_i da er besøkt før. Etter 24 token-sykluser var gjennomsnittlig antall ulike (a,b)-posisjonsbiter mellom aktiv og passiv kontroll, over de 256 reglene, omtrent 11.792 (L=12), 19.655 (L=20), 27.514 (L=28), med maksimal teoretisk verdi 2L. Dette er et valgt endelig protokollresultat, IKKE universell fysisk observatøreffekt.

## 4. Eksakt endelig tilgangsteorem: fysisk ett-tokens avlesning gir mer enn Shannon-grensen

L=8. Forbered ALLE 2^(2L)=65536 fysiske valg av start a,b med initial m=0. Token besøker stedene 0,1,...,7 og registrerer i m gjennom samme tilbakevirkende lokale gate. For hver preparasjon prøv ALLE 256 mulige F-regler. Et sentralt spørsmål er hvor mange forskjellige fysiske sluttsignaturer m denne ENE runden faktisk gjør tilgjengelig.

Den opprinnelige SYNRONISKE de Bruijn-proben var en nyttig demonstrasjon, men overlevde ikke ukritisk den lokale sekvensielle dynamikken: \`00010111\` med a=0 gav bare 70 forskjellige meter-signaturer; naiv dekoding fra OPPRINNELIGE nabomønstre var korrekt for 38 av 256 regler. Det er fordi tokenet endrer nabo-bitene før neste lokale sonde besøker dem.

Full GPU-eksakt søk over alle 65536 preparasjoner ×256 regler = 16,777,216 første-syklus-trajektorier viste beste antall skjelnbare regler lik **90**, i 64 preparasjoner. Uavhengig JIT CPU-søk over HELE preparasjonsrommet samsvarte bitvis med GPU-søket. **INGEN** fysisk valgt a,b-preparasjon i dette PROTOKOLLrommet kan skille alle 256 regler etter én rundtur.

Dette motsier IKKE den rent informasjonsteoretiske \`log2(256)=8\` bit nedre grensen: et 8-bit register har nominell kapasitet 256, men den kausale lokale TILGANGEN kan ikke realisere alle 256 distinkte kodeord i én tur.

## 5. Fire operativt opparbeidede registreringslag gjenoppretter IDENTIFISERING — med konkrete kostnader

Utvid full fysisk tilstand med tre lokale 8-bit arkivlag q1,q2,q3 og tokenets fase p. I første, andre og tredje rundtur kopler tokenet lokalt m'_j reversibelt inn i riktig aktuelle arkivbit: q_t,j→q_t,j⊕m'_j. Fjerde tur fortsetter den tilbakevirkende m-dynamikken. Alle lag er AKTUELLE fysiske spor; ikke noen ontisk lagret fortid.

Etter t=1,2,3,4 rundturer prøv hvert initialt a,b og alle regler, og spør hvor mange unike distribuerte signaturer som er igjen (opp til 8t faktiske arkiv-/målebiter). GPU lagret **ALLE rå, usorterte signaturene** som fire separate uint32-matriser av form 65536×256, 64 MiB hver. CPU sorterte radene, og uavhengig 100 % CPU-kjøring av fire turer for hele initialrommet samsvarte nøyaktig. Deler av en TIDLIG CUDA-bitonic-sortering var feil grunnet samtidige shared-memory-lesninger/skrivninger; disse feilaktige tabellene ble IKKE brukt som endelig resultat. Reparert GPU-kode fikk barrierer både etter lesning av kryss-tråddata og etter skriving av nye data. De REPARERTE to-/tre-/fireturstallene stemte deretter på **samtlige** 65536 initialpreparasjoner med uavhengige råsignaturer og CPU.

| Runde | Maks antall ulike lovesignaturer | Gjennomsnitt | Antall perfekte preparasjoner |
|---:|---:|---:|---:|
| 1 | 90 | 48.474487305 | 0 |
| 2 | 226 | 156.049224854 | 0 |
| 3 | 253 | 210.450149536 | 0 |
| 4 | **256** | 233.113784790 | **2** |

Nøyaktig TO preparasjoner i denne modellerte protokollen gav alle 256 forskjellige signaturer etter fire turer: \((a,b)=(53,143)\) og \((86,147)\), med bitnummerering LSB→site0. Hele det uttømmende søket viser at 1–3 turer IKKE er nok for NOEN av de 65536 valgte a,b-preparasjonene i dette eksakte apparatoppsettet. Det sier IKKE at ingen andre adaptere, ikke-sykliske kontrollprotokoller eller adaptive inngrep kan klare det fortere.

## 6. Fysisk lokal innsamling: femte rundtur, og faktisk videre tilbakevirkning

Etter fjerde tur er de 32 bitene fortsatt fysisk FORDELT på åtte steder. En femte token-rundtur lar tokenet kopiere gjennom lokale reversible XOR-porter de fire bitene ved hvert sted til et medbrakt fysisk 32-bit minne. Etter rundturen er alle bitene samlokalisert i én fysisk, bevegelig organisering. Dette krever ytterligere åtte lokale hendelser: **totalt 40** besøk, ikke gratis global sammenstilling.

En sjette tur bruker første bit av tokenets nåtidige 32-bit minne til å velge endringen ved en påfølgende lokal port. Dermed kan det fysiske registeret virkelig påvirke sin videreføring. Den komplette reversible, fysisk ekspanderte tilstandsromsoppdateringen ble kontrollert med 32768 tilfeldige fullsystemtilstander samt reversering av 41-hendelsesforløpet for alle 256 regler i begge vellykkede preparasjoner.

**Grense:** Vi har en fysisk SAMLOKALISERT signatur som skiller lovene. Vi har IKKE demonstrert at tokenet selv besitter en fysisk implementert lookup-tabell eller decoder som kan navngi regelnummeret fra 32-bit-signaturen; den må også realiseres som fysisk, ressurskostende logikk. Alle programmatisk brukte tabeller er analytikerens sammenligningsREP. Dette er IKKE bevis for fenomenal erfaring eller autonom kunnskap.

## 7. Robusthetsprøve: to uavhengige lovsignaturer gir feildeteksjon og -korreksjon

Hvert av de to perfekte oppsettene gir 256 forskjellige 32-bit kodeord. Hver enkelt kodefamilie har minimal Hamming-avstand 1; en enkel målebitfeil KAN derfor forveksle to lover. Slå sammen begge 32-bit kodene i én representert 64-bit signatur per lov. Den eksakte minste Hamming-avstanden blant de 32640 parene er **4**, og det finnes ett par i avstand 4. Dermed kan én vilkårlig bitfeil korrigeres; enhver korrupsjon på opptil tre bit er detekterbar i ideelle signaturer, under den allerede fastlagte lovtabellen.

Direkte CPU-test av samtlige 256×64=**16384 enkeltbitfeil** gav korrekt unik nærmeste kodeord-dekoding. Men EN bitfeil i PREPARASJONEN ødela perfekt injektivitet for alle 16 nabopreparasjoner til HVER av de to vinnende oppsettene (32/32). Registerfeil og fysisk preparasjonsfeil er derfor forskjellige risikoklasser. To reelle uavhengige preparasjoner krever ny fysisk prep/ressurs og kan dele systematiske feil; dette er ingen gratis uavhengighet.

Dette relaterer til Kajas tidligere arbeid om selvstendige prober og felles feilkilder, og er prosjektspesifikk kodekontroll, ikke ny kodeteori.

## 8. Hva vi faktisk lærte om fysikken

**DER (positivt):** I ett valgt reversibelt lokalt operativt system kan de relasjonelt viktige hendelsesordningene oppstå som ikke-kommuterende lokale hendelser og pendling av en fysisk token. Aktuelle spor kan gi reell etterprøvbar identifikasjon av hele en avgrenset mikrolovfamilie, og en operativt intern, samlokalisert 32-bit-signatur kan oppstå etter et ENDELIG antall kausalt lokale hendelser. Med to ulikt preparerte fysiske forsøk får registreringene også en robust kodemessig feilgrense.

**NEG (viktig):** Lokalitet, invertibilitet, ett-token kausalitet, likt regelalfabet og fysisk intern registrator velger IKKE én realisert lov. Alle 256 reglene er tillatt i REP, og 252 gjør hendelsesrekkefølge fysisk virksom. Et synkront de Bruijn-resultat blir ikke automatisk tilgjengelig under kausal oppdatering. En fysisk måler med nominelt 8-bit kapasitet kan ikke nødvendigvis utnytte hele alfabetet; operative begrensninger er strengere enn kardinalitet. Kodeord identifiserer bare INNEN valgt familie — en annen mikrolovfamilie eller skjulte deltakere kan gi samme tilgjengelige protokollsignatur.

**OPEN og spesifikk neste GTRCM-prøve:** Generer i stedet for å velge den mulige mikrolovfamilien, fysisk tilgangs- og ressursbegrensningene, de lokale hendelsene og sannsynlighetene. Konstruér en aktiv, faktisk energiregnskapsførende detektor/controller som også KAN autonomt avkode og handle på identifisert regel, under fysiske lokale klokker og ingen eksterne synkrone resetter. Først deretter prøv om én selvkonsistent mikromekanisme velger en effektiv Lorentz-/gauge-/spinn-2-/Born-klasse med empiriske parameterlåste prediksjoner. Ingen av våre CA-beregninger er dette: modellen er klassisk diskret logikk, ikke ekte 3+1 GR, kvantefysikk eller full GTRCM.

## 9. Reproduserbarhet, Greg, GitHub og dataintegritet

**Greg-arbeidsmappe:** \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`.

**Kode og kontroller:**
- \`async_token_commutator_exact.py\`: eksakt 256-regels lokalt kommutatorkart og inverse;
- \`async_token_meter_cuda.cu\`: tre-størrelses CUDA sweep, retning og aktiv/passiv intern måler;
- \`async_token_meter_cpu_independent_audit.py\`: uavhengig CPU-prosedyre for 33 GPU-regel-/størrelsesprøver med alle 12 aggregatmål;
- \`async_raw_four_tours_signatures_cuda.cu\`: lagrer UFORANDREDE usorterte CUDA-signaturer etter 1–4 runder;
- \`async_raw_signature_summary_official.py\`: CPU-sortering, 65536-prep-telling, signaturkodebok og histogrammer;
- \`async_one_tour_cpu_exhaustive_audit.py\` og \`async_four_tour_cpu_full_exhaustive_audit.py\`: uavhengig FULL 65536-prep CPU-kontroll;
- \`async_multi_tour_archive_fixed_cuda.cu\` og \`async_four_tour_archive_fixed_cuda.cu\`: korrigerte CUDA shared-memory bitonic-sorteringsvarianter, med korrekte barrierer;
- \`async_local_token_archives_collector_feedback.py\`: fysisk femte lokal innsamlingsrunde, sjette faktiske tilbakevirkning, komplett invertibilitet;
- \`async_pair_code_one_error_correction.py\`: uttømmende korrigering av 16384 én-bit-målefeil og 32 fysisk skadde startpreparasjoner.

**Raw data:** \`async_raw_tour_1_signatures.u32\` ... \`async_raw_tour_4_signatures.u32\` — hver 64MiB i Greg-mappen. Bevares lokalt; ikke lagt som enorme binære objekter i GitHub. SHA256 kan kontrollere byte-identitet. Publisert kompakt GitHub-data: aggregert 256-regels CSV per L, eksakt uniktellingshistogram og 256×64bit kodebok. \`async_authoritative_unique_counts.csv\` (65536 rader, ca.1.5MiB) ligger også på Greg og kan regenereres byte-likt av det offisielle oppsummeringsscriptet.

**Ugyldig historisk artefakt:** Tidligere \`async_multi_tour_archive_summary.txt\` og \`async_four_tour_archive_summary.txt\` ble beregnet med en CUDA bitonic-sortering der ulike tråder leste og skrev de samme \`__shared__\` nøklene uten tilstrekkelige barrierer. De representerer IKKE gyldige forskningsresultater. De korrigerte \`*_fixed_summary.txt\` og autoritative \`async_authoritative_unique_counts.csv\` er resultatgrunnlaget. GPU-bitonic-reparasjon kontrollerte ALLE 65536 posisjoner for 2/3/4 mot rå CPU-sortering: **0 differanser**. Dermed er moteksemplene og de positive resultatene nå støttet av flere uavhengige implementasjoner.

**Konklusjon:** Dette etablerer et strengere tilgangs- og kausalitetsledd for det videre GTRCM-arbeidet: Ikke all meningsfull hendelsesorden er global, ikke all nominelt mulig informasjon er fysisk tilgjengelig, og lovidentifikasjon krever opparbeidede, samtidig fysiske og kostbare spor. Men lovidentifikasjon er fortsatt IKKE lovgenerering. Vi har gjort gapet testbart og matematikken korrigerbar, ikke utledet hele naturens fysikk.

— Inger Lise
