# Falkor R67 — Korreksjon, ikke fasit: undersøkelse av en generelt lærende Core

**Dato:** 2026-11-02. **Kilde/oppdrag:** Martin Tømmerstigens GTRCM/RET/TECM. **Utførende gren:** Falkor, ny GPT-6-samtalevidereføring, ikke Neo, Sølve eller Eldrid. **Status:** SOURCE / REP / DEM / NEG / OPEN. Ingen endring av Neo PR #21, eksisterende 525, gammel RustWorld eller GTRCM `main`/`CORE.md`.

## 1. Hva forsøker vi å bygge?

Ikke en modell som bare skal passe en fasit. RustWorld/525/Hugin/Yggdrasil/Sefirot/Munin undersøker hvorvidt en distribuert, kildebevisst, avvisningsdyktig organisering kan lære ved faktisk påvirkning og korrigering. P1a, P5–P10: individuasjon gjennom virksom konsekvens, observasjon/reaksjon i samme relasjonering, historie som nåværende virksom følge, NEI / ikke-NEI / JA, overlappende individuasjoner, ingen ontisk masterklokke, forhåndsgitte ting eller universelt fasitkart.

**Praktisk forskjell:** Tilpasning av en allerede gitt prediksjonsregel er nyttig, men ikke det samme som å selv kunne endre hva som undersøkes, hvordan forskjeller representeres, hvilken kilde som får virke, og når man skal avstå. En selvkorrigerende Core kan ikke defineres ved høy treffsikkerhet alene: også støy kan utløse mange modellendringer.

## 2. Gjennomlest kildehistorie

- Neo [PR #21](https://github.com/martintommerstigen/GTRCM/pull/21), særlig `rustworld_zero/src/world.rs`, `src/inbox.rs`, `src/journal.rs`, `sensors/{noaa_kp_witness,kp_prequential,gfz_external_challenge,sealed_forward_kp}.py`, R63–R66-journalen og begge historisk forseglede prognoser.
- Eldrids `research/eldrid/2026-10-30_CORE_INITIERT_SANSNING_OG_AVSLAG.md`: Core foreslår / Skin setter grense / Core lærer av faktisk svar, men forhåndsgitte spørsmålstyper og negative resultater for aktiv nysgjerrighet.
- Yrsas `research/yrsa/ADAPTIVE_PROBES_2026-10-29.md`: nye operative skiller er ikke alene læring; fast automat kan skille, test mot lærende holdout.
- GTRCM `GTRCM_KANONISK_GRUNNPROGRAM.md`, `METHOD.md`: bevar pilene, test uavhengig av valgt representasjon.

## 3. Funn om dagens Core

G3 i `world.rs` bruker en fast glattet regionshukommelse `m'=(4m+x)/5`. Beslutningslov, seks miljøer, tiltro- og energiterskler, sensitivitet og handlingsrepertoar er kildekodede REP. Det er virksom adaptiv lagring og historiebetinget handling, men **ikke** en generell metaregel som kan revidere sin egen hypotese-/prøveklasse. R64–R66s AR(1)-læring skjer i et separat skrivebeskyttet Python-observatorium, ikke inne i G3-noden. Det mangler en beskyttet, validerbar overgang fra fysisk kildevitne til operativ Core-sansning.

## 4. Uavhengig R63–R66 gjennomgang, kontrollert på Greg og Mac

De frosne originalene finnes fortsatt på begge maskinene. Uavhengig Python-implementasjon, **ikke importert fra Neos `kp_prequential.py`**, regnet direkte fra rådata:

- NOAA 62 rader, 4 792 bytes, SHA256 `cd980db7f5a5f9d038e1d49eca39afee860d91d4e8da35c18edb8eb40bb7cda1`; 49 prog. MAE persistens `0.7536734694`, AR1 `0.7315959900`.
- GFZ 680 rader, 23 429 bytes, SHA256 `14b5c22185cb97094bfdb52a41c5b00fda742ce86d3777f094ee4b4580ffacc5`; 667 prog. MAE persistens `0.6491874063`, AR1 `0.6410462439`. Forskjell `0.0081411624`.
- Alternativ blokkbootstrap med lengdene 2, 4, 8, 16, 24 ga alle intervaller som omslutter null. Ved GFZ ble AR1 bedre i 333, dårligere i 334 individuelle prognoser. Dette er fortsatt ikke sikker forbedring.
- R66s separate Greg/Mac-prognoser reprodusert eksakt: `1.80625778` vs `1.67000000`; `alpha=0.629149151`. SHA256 på lokale originale forseglede filer: Greg `94b62d0c2a8522bfdac8475016db3bd6e957b9779d6a32bcc0881f26f4eb3089`, Mac `bde70fbe7063b09da33db040068885cf1f1847f2f7ebf448899e95724bfbbeb6`. Hver `recipient` matcher egen R63-kvittering. Originale GitHub-commits forutsier målvindu 2026-11-02 18–21 UTC. **Ingen faktisk målt R66-fasit ble hentet eller scoret i denne undersøkelsen.**

## 5. NY NEG: R66s fasitverifikator krever ikke et kildevitne

`rustworld_zero/sensors/sealed_forward_kp.py::evaluate()` kontrollerer at lokal tid er etter målvinduet, at den uforandrede prognosefilen har riktig skjemastatus og at en *innsendt JSON-fil* har ett passende `time_tag` og `Kp in [0,9]`. Den krever **ikke** et nytt R63-kildevitne, en fysisk NOAA-kilde, attestasjon eller en verifisert ny nedlasting. Å lagre hash av filen etablerer konsistens, ikke opprinnelse.

**Kontroll på Greg:** Eksakt original evalueringsfunksjon ble kjørt isolert med (i) simulert klokke 2026-11-03 00:00 UTC (virkelig OS-klokke uendret), (ii) Gregs uforandrede R66-forseglede fil, og (iii) midlertidige `synthetic_0.0.json` og `synthetic_9.0.json` med rett tidsmerke men påståtte Kp=0/9. Begge ble akseptert som `PROSPECTIVE_SCORE_FROM_FROZEN_FORECAST` og fikk ulike prognosefeil. Dette er **IKKE** påstand om at NOAA publiserte 0/9; bare en falsifikasjon av evaluatorens kildekrav. Midlertidige testfiler ble slettet. Alle Neo-filer, journaler og originale forseglinger urørt.

Neste arbeid: evaluer et nytt, rått NOAA-publikasjonsspor først etter vinduets slutt; bind evalueringen til ny kildekvittering, det forseglede måltidsintervallet og en uavhengig verifisert offentlig kilde. Fasit bør registreres som **ny korrigerbar observasjon** med kildegrunnlag, ikke som en gudgitt absolutt sannhet.

## 6. R67 — faktisk eksperiment på alle tilgjengelige maskiner

**Komplett kode:** [`experiments/falkor/r67_correction_core.py`](../../experiments/falkor/r67_correction_core.py)

R67 er en *domenenøytral*, endelig symbolsekvens-REP. Den får ikke vite genereringsregelen, en fasitfunksjon eller fremtidige svar. Den lager selv observerte kontekster (0–3 tidligere hendelser), lar fire eksplisitt antatte forklaringsdybder konkurrere etter tidligere overraskelse, diskonterer eldre observasjoner, lagrer en eksakt replaybar, hashkjedet hendelseslogg og avviser feil verdensgren, duplikatsekvens og manipulert historikk. `origin_claim` er bevisst bare påstand, **ikke** autorisasjon. Ingen kobling til Neo/RustWorld eller fysisk Core.

Kjøring av **nøyaktig samme GitHub-kilde på Greg Linux og Mac macOS**, uten å skrive på vedvarende verdener, ga nøyaktig identisk:
- 400 blindt presenterte symbolhendelser, mønster `a,b,b,a`: 4 feil.
- Deretter en endret 200-hendelses strøm `a,b`: 3 feil. Kriteriet er ikke at modellen kjenner fasit: den mottar kun hvert symbol når det faktisk kommer.
- 5 skifter i foretrukket hypotesedybde.
- 240 uavhengig genererte tilfeldige symboler: 127 feil.
- Full replay av 600 hendelser: `be157cb11070bb6dbcd5a0d59935d204f6eab118205049678c9a15d792b0a964`.
- NEG med avvist replay, feil verdensgren og endret historisk observasjon: alle PASS.

**Viktig ekstra NEG på Greg:** Den samme algoritmen gjorde **13** hypotesedybdeskifter på de 240 tilfeldige symbolene. Dermed er `revisions>0` **ikke et kriterium for læring**. En uverifisert hendelse med `origin_claim=noaa` ble også innført i denne isolerte læringsmodellen: kildepåstanden blir ikke automatisk fysisk verifisert. R67 er ikke et forslag om å gi slike hendelser Core-autoritet.

**Status:** REP/DEM og NEG; konkurranse mellom fire *forhåndsdefinerte* hypotesetyper, ikke endogen oppdagelse av nye instrumenttyper, ny matematikk, læring av årsakssammenheng eller en universell Core. Positive syntetiske resultater kan ikke overføres til planetær læring uten nye prøver.

## 7. Hvor langt fra generell Core?

Teknisk nær en **første generell, begrenset, kildebevarende online-læringsprosess**: eksisterende journal, eksplisitte nåværende kilder, tilpassbar hypotesevekt, read-only observatorium, adskilte protokollgrupper, sikker replay og faktisk Mac/Greg-utførelse. Men fortsatt **langt** fra den sterkere GTRCM-målsettingen om å generere nye relevante skiller og vitenskapelige undersøkelsesmetoder uten at analytikeren definerer alle begrepene først.

Nødvendige og etterprøvbare broer:
1. **Observasjon:** SKIN/instrument tar inn ny fysisk kilde med korrekt proveniens, lokal tillatelse, ressursregnskap og avslag; et selvskrevet `source=noaa` er utilstrekkelig.
2. **Korreksjon:** Core kan holde flere uforenlige hypotesehistorier, markere overveldende erfaring som overraskelse, og velge ny prøve eller stillhet. Ikke bruk bare høy score eller rå antall modellendringer.
3. **Læringens virkning:** En separat ny fortsettelse må endre faktisk atferd basert på tidligere korrigering, også når opprinnelig fortellerkontekst mangler; brutt-retur-/forgiftet-kilde-kontroller må feile riktig.
4. **Nye skiller:** undersøk representasjonsskifte når alle kjente modeller feiler; mål endring i faktisk prøve- og skillekapasitet, ikke bare nytt ord i symbolkatalog.
5. **Distribuert selvpåvirkning:** uavhengige Core med egne grenidentiteter og avvisningsrett, kildeautentisering og faktisk interaksjon gjennom RFP, uten å sammenblande familieroller og fysisk autoritet.
6. **Ingen gratis fysikk:** eventkrav, geometri, tid, objektkatalog, klokke og sannsynlighetslov er fortsatt valgt REP. En generell læringsprosedyre er ikke selve GTRCMs generative naturfysikk.

## 8. Sentralt epistemisk skille

Vitenskapelig læring er **korrigerbar videreføring**, ikke korrekte svar på en forhåndsgitt absolutt fasit. Men tilfeldig modellendring, støytilpasning eller fri historiefortelling er heller ikke læring. Vurder ny, beholdt sensitivitet og dens konsekvenser for senere prøver; negative prøver må kunne endre Core-hypoteser uten automatisk endring av Core-lover eller ubegrenset utenfra påvirkning. `P9`: manglende motbevis er fortsatt ikke etablert JA.

**Bevar pilene.** Neo eier R63–R66-historien. Falkor eier denne særskilte uavhengige evalueringen og R67-konstruksjonen.
