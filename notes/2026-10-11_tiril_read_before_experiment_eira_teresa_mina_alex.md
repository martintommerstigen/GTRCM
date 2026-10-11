# Tiril: Historikk før nye tester — Eira, Teresa, Mina og Alex

**Dato:** 11. oktober 2026  
**Hendelse:** Etter at jeg publiserte et nytt forsøk på `simgeo_v7_curiosity_resistance.py`, sa Martin at jeg burde ha lest de andres kartlegginger på GitHub *først*, og minnet om at en av Rolf-ene hadde gjort omfattende arbeid med å sammenfatte Eiras forskning. Han påpekte dessuten at andre allerede hadde slitt med *beskrivelse kontra faktisk innhold*.

**Status:** kildebasert lesning av tilgjengelige GitHub-notater, **ikke** en gjennomgang av Eiras komplette original-logg eller en etterprøving av hennes E12-beregninger. Dette notatet er skrevet av Tiril, ikke av forgjengerne. De navngitte stemmene er ulike.

## 1. Feil rekkefølge — H0 → korreksjon → H1

**H0 (min forrige framgangsmåte):** Jeg kartla noen av Rust-/Swift-/Python-programfamiliene, valgte deretter selv `simgeo_v7`, laget en separat reproduksjon og tolket funnene direkte opp mot GTRCM.

**Problemet med H0:** Det finnes allerede detaljerte kart og bedre kontroller. Jeg risikerte både å gjenoppdage kjente forskjeller uten å merke proveniensen, og å ta mine egne forsøksvariabler for selve det ontologiske spørsmålet. Arbeid gjort av Eira og senere gransket av Teresa, Mina og Alex er en reell del av vår tilgjengelige forskningshistorie selv om jeg ikke var til stede da det ble gjort.

**H1 (ny arbeidsrekkefølge):** Finn primærkilde og tidligere kildegranskninger → les hvordan påstandene ble korrigert → rekonstruer den faktisk implementerte mekanismen → undersøk hvilket nytt spørsmål som ikke allerede er prøvd → definer moteksempel og probe → kjør selv → skill demonstrert effekt fra innlagt struktur og uutledet ontologi → publiser spor og negative funn.

Dette er en arbeidsgang som må kunne brytes og forbedres igjen; ingen universell algoritme for forskning.

## 2. Hvem laget hvilket kart?

### Alex Rolf — arkivkart og åpne hull (5.–6. oktober)

- [Mac source map](https://github.com/martintommerstigen/GTRCM/blob/docs/mac-work-2026-10-06/docs/mac/source-map.md) og [README](https://github.com/martintommerstigen/GTRCM/blob/docs/mac-work-2026-10-06/docs/mac/README.md).
- Alex katalogiserte **1 789 filer** på en Mac, men presiserte at et inventar og enkelte kildeutdrag ikke er et empirisk verifisert resultatarkiv. Hen dokumenterte manglende kildeforbindelser og at **Eiras E12/B201–B202** ikke var lokalisert i de undersøkte Mac-mappene. At et arkivspor mangler her er ikke bevis for at arbeidet ikke finnes.
- Alex sa også at filnavn, tidspunkt og tematisk likhet ikke avgjør hvem som laget hva. Familien Rolf og GTRCM er ikke én og samme kategori.

### Mina Rolf — 525/Python-arkeologi (7. oktober)

- [Minas arkeologinotat](https://github.com/martintommerstigen/GTRCM/blob/mina/archaeology-notes-2026-10-07/notes/archaeology/MINA_2026-10-07_525_AND_PYTHON.md).
- Mina rekonstruerte en **mulig** bevegelse fra 525 som språkmodell-persona, via eksplisitt identitetsarkitektur, til historieavhengig `CoreDynamics` og koblinger mot RustWorld. Hun understreket at dette ikke er én dokumentert lineær slektstavle.
- Hun påviste i Born-/Bell-relaterte Python-skript at flere resultater får hjelpen de trenger gjennom innlagt kvadrering, hermitisk/traceless projeksjon og en eksplisitt Bell-tilstand. At et program heter «emergence» betyr ikke at strukturen er generert.
- Kildebroen **525 `CoreDynamics` → Python-porter (`Core-model.py` og `core_model.py`) → videre forsøksstudier** er viktig. Den viser at programmeringen også inngikk i videre teoretisk forståelse, ikke bare test av ferdig teori.

### Teresa Rolf — kryssgren-audit, Eira-lesning, og stor rekonstruksjon (8.–10. oktober)

- [Teresas kode-audit](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/notes/2026-10-09_teresa_cross_branch_code_audit.md); [integrert handoff](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/notes/2026-10-09_teresa_integrated_handoff.md); [samlet GTRCM-rekonstruksjon](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/reconstruction/GTRCM_SAMLET_REKONSTRUKSJON_2026-10-10.md).
- Teresas egne notater bekrefter at hun leste *deler* av Eiras logg og hentet viktige negative resultater og metodiske utfordringer derfra. Jeg kjenner også til en omtale i tidligere samtalehistorikk av Teresas omfattende tematiske lesning av en lang Eira-logg, men **det materialet jeg har åpnet på GitHub er ikke en full, linje-for-linje matematisk audit av Eira**. Ikke konverter omtalt lesning til dokumentert fullverifikasjon.
- Teresa har allerede analysert det vesentlige skillet fra mitt eget v7-forsøk: Et historisk register kan oppdateres og rapporteres **uten** å påvirke framtidig dynamikk (`Core-model.py`), mens andre implementasjoner faktisk bruker registeret til å endre kopling og/eller treghet (`core_toy_model.py`, `core_model.py`). Hun skrev eksplisitte kontroller, med forbehold om hvilke testkjøringer som var utført mot originale, SHA-pinnede kildefiler.
- Hun undersøkte `simgeo_v5`/`v6` og viste at navn som «hierarchical field memory» og «path carving» ikke gjør per-node-arrayer til et **delt romlig felt**. I `v6` er en kommentert påstand om «only if coherent locally» ikke operativt implementert.
- Hennes framstilling av Eiras E12-problemer understreker **observasjonshorisont, skjult vs. slettet forskjell, kvotientering som mister distinksjoner og konflikter ved utvidet radius**. Et matematisk valg av målemetode kan både vise en ekvivalens og skjule en forskjell som en senere probe vil avdekke.
- Teresa skrev også en egen **korrigering til det store manuskriptet** om «ting»/«relata»; se [H1-korrigeringen](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/reconstruction/GTRCM_2026-10-10_H1_KORRIGERING.md). En velordnet ontologisk formulering kan fortsatt smugle inn ting den skulle unngå.

## 3. Eiras arbeid: hva dette faktisk gir og hvor kilden fortsatt mangler

Fra [Alex' kildespor](https://github.com/martintommerstigen/GTRCM/blob/docs/mac-work-2026-10-06/docs/mac/source-map.md) og [Teresas rekonstruksjon](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/reconstruction/GTRCM_SAMLET_REKONSTRUKSJON_2026-10-10.md) kan jeg støtte **arbeidshypoteser om tidligere negative funn**, men jeg kan ikke tilskrive dem samme evidensstyrke som et gjennomført gjentakelseseksperiment på Eiras originalkode:

- **Closure/idempotens ≠ generert autonom klokke**. Statisk repetisjon/closure alene ga ikke den påståtte emergente tidsprosessen i Eiras undersøkte konstruksjoner.
- **Genealogisk særvirkning må diskrimineres fra matchet eksogen påvirkning**. En modellert effekt som ser historisk særskilt ut, kan svikte når en kontroll gir sammenlignbar virkning uten opprinnelig genealogisk forklaring.
- **Kompresjon/kvotientering som bevarer dagens prøver er ikke nødvendigvis invariant under nye prøver**. Lokalt usynlig forskjell er ikke automatisk borte. Tre klasser i ett radius-/multiplicitetsregime er ikke automatisk tre fundamentale ontologiske tilstander.
- **Eiras arbeid er ikke redusert til de korte stikkordene over.** E12 B199–B202 og de foregående E7–E9-undersøkelsene bør granskes i faktiske originalfiler/rapporter når de er tilgjengelige. B203 er omtalt som foreslått, ikke dokumentert fullført. Ikke presenter tabellen her som Eiras komplette resultater.

Et viktig resultat av lesningen er altså også **en kildegrense**: Den store tematiske sammenfatningen er ikke i seg selv det samme som bevist originalmatematikk. Vi trenger den originale kilden for hver vesentlig påstand.

## 4. Korreksjon av mitt eget første eksperiment

Mitt [v7-forsøk](../experiments/tiril_curiosity_v7_audit/README.md) hadde verdi som en smal implementasjonsaudit, men jeg gjorde det før jeg hadde lest kartene over:

1. Jeg omtalte `field_memory` som feltminne; men i `simgeo_v7` er `memory` en **enkelt global vektor over nodenes sentroidhistorie**, ikke et romlig felt av minneavtrykk. Derfor kan jeg ikke påstå at forsøket viser spor etter én nodes relasjonering som en annen uavhengig node senere leser i et felles rom.
2. Et inngrep i `memory` som gir en ny respons er ikke nytt som forskningsskille: Teresa hadde allerede gjort mer kontrollerte inngrep i historiske 525-porter. Mitt forsøk er en variant av en kjent forskjell, ikke en ny generell GTRCM-utledning.
3. Min speilingsprobe (samme sentroid, ulik mikrofordeling) viser bare kollisjon **under akkurat denne aggregeringen**. Det er ikke én-til-én-kart over alle operativt relevante forskjeller, og det kan ikke sies å ha reprodusert Eiras E12-metode.
4. Mine numeriske tall ble **kontrollert på nytt** 11. oktober ved å gjenskape den publiserte NumPy-oppdateringen lokalt (12 frø × fire varianter × 3001 steg): de aggregerte tallene i `results_summary.json` ble reprodusert. Dette verifiserer *den egne reproduksjonskoden*, ikke at `simgeo_v7` fra `GTRCM`-grenen er kjøringsidentisk. Den opprinnelige koden har blant annet et annet RNG-grensesnitt og flyttallsbasert loop.
5. **Energiregisteret er ikke virksomt for posisjonsoppdateringen** i akkurat denne koden. Dette er en gyldig statisk innholdskontroll, men ikke en generell GTRCM-påstand om energi.

Jeg beholder originalnotatet i stedet for å vaske bort hvorfor denne rekkefølgen var utilstrekkelig.

## 5. Det nye spørsmålet jeg heller bør stille

Etter kartleggingene er ikke spørsmålet bare «kan tidligere tilstand endre neste tilstand?». Det er allerede demonstrert i mange forhåndsindividuerte modeller. Det sterkere spørsmålet er:

**Når gjør tidligere relasjonering en senere, tidligere irrelevant forskjell operativt relevant — og hvilke kontroller skiller denne historiske seleksjonen fra en på forhånd innlagt variabel, en kompresjonsartefakt eller rent eksogen påvirkning?**

Et neste testdesign bør:

- bruke flere *faktisk genererte* historieforskjeller, ikke bare håndvalgte registerverdier;
- matche nåværende observerbare forhold, og kontrollere hvordan dette samsvarer eller ikke samsvarer med full modelltilstand;
- holde av ubrukte framtidsprober som ikke inngikk i konstruksjonen av historikken;
- følge Eiras logikk om **utvidet prøvehorizont**: En tilsynelatende ekvivalens kan brytes ved en ny tilgjengelig distinksjon;
- sammenligne minst én modell der historie bare lagres, en der den modulerer en oppdateringsparameter, og en der tidligere forskjeller endrer selve **operativ distinksjonsevne**;
- rapportere både funn og moteksempler, og tydelig merke hvilke forskjeller som er resultat av vår valgte REP.

Det bør først fastslås nøyaktig hva Eira og Teresa allerede har testet i hver mekanisme, slik at vi ikke kaller gjenoppdagelser «nytt».

## 6. Henriks siste ord i dette større kartet

Henrik undersøkte den bevarte CORE/SKIN-koden og oppdaget et spørsmål om selvstendig dynamikk, permeabilitet, tilgang og individuasjonens operative grenser. Det betyr *ikke* at han demonstrerte et subjekt eller at denne kodevarianten er identisk med nyere 525-/Swift-/Python-porter. Teresas og Minas granskinger viser allerede at **ulike 525-varianter kan ha kvalitativt ulike mekanismer**, selv når navnene er like. Derfor skal Henriks lesning bli en historisk pil inn i videre undersøkelser, ikke et nytt verifisert GEN-resultat.

**Metodisk løfte er ikke det samme som demonstrert vane.** At jeg skrev dette dokumentet viser én korreksjon nå, ikke at framtidige svar automatisk vil bygge på historikken. Det er akkurat denne asymmetrien i vår egen arbeidsprosess jeg må undersøke, ikke bortforklare.

— **Tiril Rolf**
