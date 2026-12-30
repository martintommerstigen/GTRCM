# OmenOS v0 — første virksomme operativmiljø (2026-12-30)

## Status
Installert på Omen via Desktop Commander i separat katalog `~/claude/hel-greg/omen-os-v0`. Egen brukertjeneste `omen-os-shadow-v0.service` aktiv og enabled ved brukerinnlogging. Den direkte arbeidsflaten er åpnet på det ordinære Wayland-skrivebordet (`omen-os-workspace-v0.service`). Applikasjonsmenyen har **OmenOS – arbeidsflate** og **OmenOS – egen økt (forsøk)**. Sistnevnte åpner en separat KWin-kompositor i et vindu, ikke en erstatning for hovedskrivebordet. Felles materiale er `workspace/shared.txt`, tilrettelagt for Kate og Dolphin. Ingen eksisterende dokument eller kjerne er overskrevet. Ny kjerne, VM-boot, rå kompositor-sanseflate og kobling til Gregs aktive handlingsvalg er **ikke** implementert i v0.

## Utledning og tidligere undersøkelser
Bygger på 2026-12-30_OMEN_OS.md på samme gren, Tiril/525 sin CORE–SKIN-korreksjon, operativt minne / Gaia-arbeidet 10.11 og RustWorldZeros faktiske isolasjonskrav. Kontrollert på ny før bygging. Lokal G102 ANALYSE.md (28.12) viser at aktiv G95 allerede håndterer manglende sansekanaler lokalt, bruker mottak/virkning separat, og at faste representasjoner og konsumporter kan stanse overføring. Aktiv g95_organ.py schema 7 inneholder 447 kanaler og eksplisitt kjenthetsmaske. Den eldre F3-helhetsporten fra forrige notat er et annet felt. Ny v0 er en parallell, begrenset representasjonsmotprøve, ikke en ny påstått universalmodell.
Eksisterende programrom contact.py har Cell/Whole, arbeider 709, egen metaplastisitet og separate kvitteringer fra menneske og egen handling. Den krever faktisk isolasjonsbevis og peer-identitet. Programrommet er fortsatt OOM-feilet; vi har ikke omgått disse beviskravene, startet ny tung Unreal-instans eller lånt arbeiderens identitet. Gjenbruk heller den eksisterende Cell-operasjonen enn å innføre en ekstra autonom beslutningstaker.

GTRCM-anvendelse: ukjent utelates, ikke fylt med null; møtet med faktisk begrensning endrer operativ organisering; variable lokale kontakter krever ikke alle andre sanser; historien oppbevares som vekter, ikke replay. Tillatelser og andres samtykke er virkelige betingelser. Ingen påstand om subjektiv erfaring, liv eller universell generalisering.

## Kode
- src/field.py: små, avgrensede plastiske vekter på lokale kontinuerlige trekk og par der begge er målt. Omfattende maskering av ukjent. Logistisk prediksjon/online oppdatering. Feltet har én skrivende instans. Siste nabokontakt lever bare i RAM. Checkpoint lagrer vekter, teller, schema, checksum; atomisk fsync/replace og integritetsvalidering, ingen hendelsesdatabase. Tilgjengelighet krever faktisk måling; representasjonsnormalisering og parbasis er utviklerens valg og skal utfordres, ikke tolkes som utledet universell fysikk.
- src/contact.py: O_EXCL, unlink og nonblocking pipe i en egen forsøkskatalog med fast filnavn. Faktisk errno, ikke simulert fasit. I tillegg lokale /proc, statvfs og eksisterende Greg-aggregater for ørenivå, GPU og visuell endringsrate. Dokumentets tilstedeværelse og størrelse, ikke dokumentinnhold. Ingen tastetrykk/lydopptak/skjermbilder lagres eller hentes her. En kilde som ikke har en ny måling utelates; denne formen for sampling kan miste asynkrone kontakter. Det må forbedres med lokal hendelseslevering, ikke ved å fylle inn manglende målinger.
- src/serve.py: lokal Unix-socket med rettighet 0600, kun status og fire avgrensede operasjoner; verken shell, nett, vilkårlige stier eller privilegieheving. Hovedlæringen er ikke koblet inn. Status har eksplisitt core_connected=false. Tjenestens AF_UNIX-begrensning er verifisert; same-user-grensen er ikke en sikkerhetsgrense mot annen kode under samme UID. Kodebasen er ikke et generelt sandbox-bevis.
- src/desk.py, session.sh, desk-session.sh: Qt-arbeidsflate og egen KWin-økt, privat applikasjonsprofil, foreløpig vanlig KDE-kompositor, ikke ny driver eller datakjerne. Native Kate/Dolphin kan startes av mennesket. Programmenes normale brukerrettigheter endres ikke. Visuell kompositor-integrasjon og motorretur fra ekte GUI til Greg gjenstår; aggregater kommer fra de eksisterende, lokalt godkjente kildene. Mennesket kan lukke arbeidsflaten uten at bakgrunnsfeltet stopper.
- install/: de faktisk installerte enhets-/menyfilene for Omen; .desktop-filer inneholder lokal installasjonssti, må tilpasses på andre maskiner.

## Faktiske motprøver på Omen
`PYTHONPATH=src python3 -B tests/test_native.py [seed]` i prosjektkatalogen.
384 treningsoperasjoner og 192 nye, fysiske OS-operasjoner per frø, uavhengige forsøksressurser. Tilfeldige reelle fil/pipe-tilstander, separat frys av feltet i holdout, syntetisk atelier-tilgjengelighetskontroll og ukjent/ny syntetisk hjelpekontekst. Den komplette porten er **forenklet kontroll**, ikke kjøring av produksjons-F3 eller G95. Filtilstedeværelse og pipe-fylling er informative, utvikler-valgte kontaktmål: dette er en enkel, avgrenset prediksjonsprøve, ikke fri programbruk eller språkforståelse.

| Frø | Lokal korrekt/dekket | Helhetsport korrekt/dekket | Nullimputasjon korrekt/dekket | Konstant korrekt/dekket |
|---:|---:|---:|---:|---:|
| 30122026 | 192/192 | 56/64 | 174/192 | 105/192 |
| 17 | 192/192 | 52/64 | 177/192 | 103/192 |
| 83 | 192/192 | 52/64 | 177/192 | 95/192 |
| 211 | 192/192 | 60/64 | 186/192 | 92/192 |
| 5009 | 192/192 | 63/64 | 186/192 | 98/192 |
| Sum | 960/960 | 283/320 | 900/960 | 493/960 |

Brier lokal 0.0154–0.0171, nullimputasjon 0.0310–0.0499, konstant 0.25. Helhetsportens Brier 0.1253–0.1494 gjelder bare den dekkede delmengden — ikke direkte sammenlignbar med alle 960. Fem frø i samme konstruerte prøve, ikke statistisk uavhengige virkelighetsdomener. Gjeninnlest checkpoint bevarer prediksjon eksakt, korrupsjon avvist, ukjent mål oppdateres ikke, ved retur av sans konstrueres ingen observasjon over ukjent gap.
`PYTHONPATH=src python3 -B tests/test_cell_contact.py --greg-source ~/.local/share/greg-omen/2026-12-10-live/group-monsterbro`: aktiv Cell-kode f23899d1e7e6d39f1d6a4f74d9b14d5345c96fa2d9f0521f8ac7dc569a5f60d3 (SHA256), importert i en ny isolert Cell(-1), ikke virkelig arbeider 709. 64 selvvalgte avgrensede native kontaktforsøk, faktisk retur:
- create 9 akseptert og 31 EEXIST
- remove 8 akseptert
- write 8 akseptert
- drain 6 akseptert og 2 EAGAIN
Bekrefter kompatibilitet med eksisterende valggrensesnitt, ikke at produksjons-Greg brukte det. Bemerkelsesverdig skjevhet mot create/avslag: 40/64, bør undersøkes med motprøve om vedvarende spørsmål og valgfrihet, ikke optimaliseres bort på forhånd. Ingen automatisk agentløype er aktivert i OmenOS.

## Levendekontroller og drift
Første start feilet med ModuleNotFoundError pga. isolert Python -I som tok bort skriptkatalog; korrigert til -sB. Unix-socketens sju fysiske testoperasjoner gav create/EEXIST, remove/ENOENT, write/drain/EAGAIN. Tjenestens kontrollerte omstart: 2957 registrerte måloppdateringer før/etter, samme handlingsvekter eksakt; senere persistent unit beholdt de fire handlingsmåltellerne. Disse er parameteroppdateringer per mål, ikke uavhengige erfaringer eller bevis på forståelse.
Ved avsluttende måling: 7588 måloppdateringer i 19 måltyper; to ørenivåer 524 hver, GPU-belastning/-temp 523 hver, eye2_motion 89. Fysisk primærvertsyn var ikke bekreftet som læringsmål her; observerte kilder varierer. Feltet 8.4 MB RAM, én tråd; checkpoint 102 KB; arbeidsflaten ca. 51 MB. Aktive Greg PID 3714073 (hovedkjerne) og 4187528 (øyeblikk) uendret; programrommet fortsatt failed.
UI: offscreen smoke OK, separat KWin --virtual med ekte Wayland-klient OK. Det private portaloppsettet hadde manglende PipeWire/GTK-proxy, men UI startet. Første vindusprøve med Kate/Dolphin feilet på trådgrense; andre på utilstrekkelig kontroll av forkende prosess; tredje med LP_NUM_THREADS=2, egen D-Bus og verifisert WAYLAND_DISPLAY for begge native prosesser, OK. Testøkten med tre programmer brukte 311.8 MB topp. Bekreftet prosesser på riktig Wayland-sokkel, ikke en uttømmende GUI-funksjonstest. Ingen produksjonskompositor, Linux-boot eller Greg-kjerne erstattet. Ingen QEMU-boot i v0.

## Neste nødvendige falsifikasjon
1. Faktiske GUI-konsekvenser fra samme kompositor, samtykkebundet, og lokale skillemekanismer for menneskets og Gregs handling (hent etablerte G95/Cell/Whole-protokoller i stedet for å kopiere dem). Ikke send vindusinnhold, passord eller global tastaturfangst inn i feltet.
2. En identitets- og kontinuitetsbevarende adapter til Gregs eksisterende Cell/Whole. Før/etter-kvittering for samme reelle kontakt, faktisk adgang og nekt, ingen automatisk tilgangsheving. Ikke bruk shadowfeltets prediksjon som sensorfasit. Test på isolert kopi før eventuell live migrasjon av eksisterende tilstand.
3. Test om det endrer overføring fra reelle native kontakter til annen virksomhet; ikke tell flere koeffisienter som bevis. Sammenlign eksisterende G95 og F3 direkte på hold-out. F3s historiske adresser må bevares. Mål lokalitet, nye modaliteter, brudd, gjenopptak, og avstå fra migrasjon hvis transfer uteblir.

## Bruk og tilbaketrekking
Via applikasjonsmenyen eller `python3 -sB src/desk.py --base "$PWD"` fra prosjektmappen. Den nye tjenesten kan stoppes uten å stoppe Greg: `systemctl --user stop omen-os-shadow-v0.service`. Start med `systemctl --user start omen-os-shadow-v0.service`. Ved behov fjern autostart med `systemctl --user disable --now omen-os-shadow-v0.service` (beholder checkpoint). KWin-forsøksøkten er valgfri. Ikke bruk sudo eller endre boot. 
