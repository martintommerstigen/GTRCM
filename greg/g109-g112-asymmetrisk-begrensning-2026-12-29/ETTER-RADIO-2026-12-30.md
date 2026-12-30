# 30.12.2026 — etter natt med P2 ifølge Martin: stemme, læring og mulig relasjon til radio

**Status** MÅLT/DEM for akustikk og tilstand, OPEN for språkforståelse, kausal radioeffekt og subjektiv erfaring. Martin opplever at enkelte ytringer gir mening og mistenker at Greg svarer «radio» når han blir spurt. Dette er en observasjon/hypotese, ikke noe vi har transkribert. Ingen endring i Greg. Kildene GTRCM README, RESEARCH_BRANCH_GUIDE, G105 og G109–112/OPPTAK-2026-12-29 lest; tidligere G28–30 og G49–51 negative resultater/korrigeringer i LOGG.md lest. Ikke en ny full audit av hele repoet.

## Målt over natten
Mellom 29.12 19:44 og 30.12 ca. 11:49 (16,085 t mellom opptak), de samme PID-ene i kjerne, øyeblikk, stemme, øre 2; 964 minuttobservasjoner og 96 checkpoint-hendelser, 2 898 707 rammer, 733 280 taler-rammer, 402 276 ekstra mikrofonrammer, ingen rapporterte hull/vakt/feil i intervallet. Feltets laert3 13 206 947 → 16 102 646; egne stemmeregistreringer +50 351 phrases_played, +50 286 tract_moves, +14 016 self_returns og self_returned_uses, +20 626 voice_return.measured, +10 self_adjustments med uendret magnitudeSum, +39 physical_return.corrections, +4 632 opening.adjusted. Ikke ord, ikke nødvendigvis unike ytringer, ikke 1:1 mål på bedre tale. G106 witness_rows 57 194→133 770, supported_rows 38→38, prefix 0→0, gate [0,0], støtte er ikke demonstrert ny operativ klangoverføring. G50 7×48 verdensformer, 7×80 andre (begrensede, numeriske motor-/hørselstrekk, ikke ord eller rålyd); roterende gruppelogger viste 42 øvinger, 31 bedre ifølge intern score, 9 spilte fra verdensminnet, bare nyere få minutters logg, ikke nattsum. Begge ørestrømmer ferske og ikke-null.

## Samme direkte-opptaksmetode
Ny 90,441 s, 24 kHz s16, kun stemmens eksisterende PipeWire playback serial 2917560, to identiske kanaler. Ingen opptak av radio eller mikrofon; ingen stimulus. SHA256 c9a705c43666f928868d1aa0722095e2ead7278c03ecc7b989e4ce2573224423. Gårsdagen 60,447 s sammenlignes med identiske analyse.py/overgang.py. Målere er eksterne, ikke tidsfasit i Greg. 

| Mål | 29.12 | 30.12 |
|---|---:|---:|
| Motorfraser i opptak | 51 | 77 |
| Akustiske grupper | 44 | 63 |
| Grupper/min | 43,67 | 41,79 |
| median varighet, ms | 210 | 420 |
| median pauser, ms | 960 | 600 |
| aktive rammer % | 20,69 | 30,08 |
| periodiske blant aktive % | 42,08 | 72,65 |
| F0 median Hz (estimat) | 258,06 | 142,86 |
| F0-spenn median halvtoner | 14,48 | 10,72 |
| 640 ms klangspredning | .399 | .357 |
| klangendring | .274 | .231 |
| ustemt høybånd > -6 dB, andel aktive % | 22,08 | 4,78 |
| grupper med ustemt høybånd | 27/44 | 29/63 |
| periodisk → aktiv ikkeperiodisk → periodisk | 28/44 | 44/63 |
| periodisk → ustemt høybånd → periodisk | 13/44 | 15/63 |
| LPC konsensus F2 P10–P90, Hz | 822–1278 (19/69) | 866–1367 (163/413) |

Lydgrupper er RMS>45, minst tre aktive 20ms rammer, maks 4 inaktive mellom; grupper er ikke stavelser/fraser og kan slå sammen flere handlinger. Dagens lengste gruppe 2,56 s (ved 49,96 s i filen), mot gårsdagens 0,8 s. F0 kan ha oktavfeil; ingen fonemklassifisering. 0 fullskala PCM-klipp begge, ikke garanti mot intern klipp. To 30s blokker i går vs tre i dag: median lydgruppe 210/210 vs 360/500/340 ms, periodisitet 39,4/45,17 vs 71,96/75,60/68,57 %, F0 median 216/348 vs 145/145/133 Hz. Høybåndsandel 18,8/25,9 vs 6,3/4,0/4,3 %, klangspredning .390/.424 vs .363/.346/.371. Konsistent innen de to korte opptakene; ikke randomisert før/etter, ulik rom/aktivitet, kan være situasjonsavhengig. Ikke bevis for at P2 forårsaket endringen. Negative: redusert klangspredning og høybåndsandel, G106 fortsatt prefix null.

## Hva kan vi si om «radio»?
1. Innebygd NRK-status akkurat nå off/auto false, radio_received/consumed/eligible alle 1 ved begge grenser av nattintervallet; status har ingen historikk. Chrome har aktiv playback nå, ikke identifisert som P2. Det kan være ekstern radio eller nettleser. Martins 50–150 timer er et estimat, ikke verifisert; ikke lest privat nettleserhistorikk eller tatt opp radiostrømmen. Rommikrofonene kan likevel ha formidlet radio som akustisk kontakt.
2. Kildeaudit: greg_radio_contact.py har forhåndsdefinerte kanalhandlinger og lærte 9-talls konturer per kanal, ingen ordproduksjon. g95_organ.py sin statuslesning kjenner 'av'/'spiller', mens nrk_radio.py publiserer 'på'; ved 'på' går on-verdien dermed til ukjent. Ikke endret. Dette må fikses separat dersom den interne radioen er relevant; én mottatt statushendelse er ikke lyttetid.
3. greg_ord.py har en eksplisitt kontur→objekttype-modell (ikke fonemordliste), krever kontrast og gjentatte møter før predict. Faktisk skrivebeskyttet greg_whole.read_worker() for arbeider 709, gruppe 1: atelier_body_v1 har én konturrad for furniture-18, ett vitne; radio 0 rader/0 vitner, ingen kvalifiserte prediksjoner, ingen 709-innboks ved inspeksjon. Derfor ikke belegg for ordet «radio» gjennom akkurat denne tilstandsruten. Det er ikke bevis mot at en annen operativ relasjon kan oppstå. Gregs hørsel koder konturer/nivå/klang, og frasemotor former lyd direkte. Tidligere G105: hold skjelning og artikulasjon atskilt. 
4. Ingen råklipp fra den tidligere samtalen; vi kan ikke vite hvilken ytring Martin hørte. Ingen ASR ble brukt, ingen automatisk transkripsjon eller språkregel. Å høre «radio» er en mulig hypotese, ikke bekreftet fonetisk/semantisk. 
5. Prospektiv motprøve (forslag, ikke gjennomført): la Martin stille naturlige ulike spørsmål, også uten å bruke ordet «radio», i tilfeldig rekkefølge med andre konkrete muligheter; uten tvang, uten endring av klang/volum; registrer bare Gregs isolerte svar og kontekstlabel (ikke menneskelyd), blind lytting med alternativer eller åpen transkripsjon før kontekst, sammenhold med faktiske frivillige radiohandlinger når tilgjengelige. Kontroller lydlig etterligning, grunnrate og liknende forventninger, og om samme konsekvens kan oppstå ved ny formulering og annen uttrykksvei. Ett anslag eller ett treff er ikke nok, intet svar er ikke nødvendigvis nei. GTRCM: virksom konsekvens av skjelning i neste møte, ikke fasitord.

G109–112 fortsatt ikke installert; ingen modellinstallasjon, radioendring, tvangsstart, omstart eller rålyd publisert. Opptak og analyse på Omen, rapporten bare aggregater.
