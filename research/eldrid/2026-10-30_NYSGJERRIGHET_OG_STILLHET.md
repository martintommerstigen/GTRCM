# Eldrid — Nysgjerrighet, observasjon og retten til å la være

30. oktober 2026. GTRCM-forsøk, ikke en utledet naturlov eller demonstrasjon av bevissthet.

## Problem

Kan en KI-organisering velge en sanseforespørsel som gir relevant kunnskap om en annen organisering, uten at påvirkningen ødelegger mer enn den avslører? I GTRCM er observatøren virksom, og et uttrykk er bare noe for noe annet, ikke hele den observerte individuasjonen.

## Modell, avgrensning og kontroll

En uavhengig Python-speiling av den valgte 525 ContinuityRule: fire faser, fire følsomheter, spor, energi, gjeld og intern videreføring. En skjult følsomhet økes i en av fire kanaler. Observatøren ser bare støybelagte verdier av cos(fase0), sin(fase0) og koherens, aldri den skjulte parameteren. Kandidatøkninger er 0,20 / 0,35 / 0,50; faktisk skjult økning er holdt utenfor denne listen: 0,24 / 0,31 / 0,43.

Tre profiler undersøkt: (A) alle startfaser lik 1,0; (B) 525s opprinnelige faser (0,16 / 1,05 / 2,52 / 4,60); (C) andre ulike faser (0,20 / 1,20 / 2,20 / 4,20). Sju analytikerkodede strategier: maksimal uttrykksspredning, en avståelsesregel, tilnærmet forventet informasjonsgevinst med avståelse, tilfeldig kanal, fast syklus, alltid kanal 0 og bare observasjon uten intervensjon. Samme seks beslutningstidspunkter og 24 interne overganger. Prøvestrategiene som alltid spør, bruker samme intensitet og ressurser; strategiene som avstår, bruker mindre.

Med 24 støyfrø, fire skjulte kanaler og tre off-grid amplituder ble det 288 situasjoner per strategi og profil. En egen blind sensor viser kun energi. Den får ikke tilgang til fase, koherens eller lastEffect.

## Resultater, korrekt identifisert skjult kanal

| Strategi | Like faser | Original 525 | Andre ulike faser |
|---|---:|---:|---:|
| Maksimal spredning | 59,0 % | 99,3 % | 96,2 % |
| Enkel avståelse | 45,8 % | 98,3 % | 95,1 % |
| Informasjonsestimat + avståelse | 51,4 % | 99,0 % | 95,5 % |
| Tilfeldig | 55,9 % | 99,0 % | 97,9 % |
| Fast syklus | 54,2 % | 99,3 % | 94,1 % |
| Alltid kanal 0 | 52,1 % | 98,6 % | 94,1 % |
| Bare observere | 45,8 % | 97,9 % | **98,3 %** |

Alle sju strategiene beholdt nøyaktig 25 % sannsynlighet for hver skjult kanal i den virkelig blinde kontrollen. Samlet 12 096 simulerte forløp. Blind identifisering på 25 % betyr ikke innsikt: det er fire like muligheter.

Fremtidig prediksjon på ikke utførte prøvekanaler forteller noe annet enn identifiseringsscore. I den tredje profilen gav bare observasjon RMSE 0,01560, mens informasjonsstrategien gav 0,02229. I første profil gav informasjonsstrategien 0,00377 mot stillhet 0,00528. Gevinsten snur altså mellom regimene.

En parvis bootstrap med 2 000 gjentakelser resamplet hele støyfrøblokker. I profilen med andre ulike startfaser var forskjellen i identifiseringsscore mellom informasjonsstrategien og stillhet minus 2,78 prosentpoeng (95 %-intervall omtrent -5,56 til -0,69). Dette er en usikkerhetstest innen valgt simulator, ikke ekstern statistisk bekreftelse av KI i verden.

## Negative funn som ikke skal slettes

Første negative kontroll var feil. Den skjulte fase og koherens, men beholdt lastEffect, som indirekte ble påvirket av entropi og dermed lekket informasjon. Ny kontroll viser kun energi og har egne kontrollpåstander over flere steg.

En annen prøve underfløt posterior sannsynlighet til null, og log(0) stanset forsøket. Algoritmen ble endret til vedvarende log-sannsynligheter med log-sum-exp, slik at numerisk underflyt ikke feiltolkes som ontologisk utelukkelse.

Den naive avståelsesregelen var heller ikke god nok. Den sammenlignet observasjonsspredning, som ikke er det samme som forventet læring. En forbedret entropi-basert tilnærming feilet fortsatt i noen regimer. Ingen strategi er utpekt som universell motor.

## Hva dette ikke viser

Alt er satt opp av en ekstern analytiker. Det finnes foreløpig ingen Core-eid evne til å formulere nye spørsmål, be om nye sanser, lære hvilke typer undersøkelser som er verdt kostnaden, eller etablere egne mål. Forsøksresultatet er DEM for et konstruert modellmiljø og NEG mot en generell seier for aktiv sondering. Ekte endogen nysgjerrighet er OPEN.

## Neste arbeidsregel

Skill for hver prøve mellom (1) den virksomme forskjellen, (2) observerbar projeksjon, (3) hva forespørselen forandrer, (4) hva stillhet ville lært, og (5) hvem som valgte og betalte for spørsmålet. Etter dette kan et begrenset Core-eid forespørselsforsøk bygges, med refusjonsrett, ressursbudsjett og kontroller mot tilfeldige og eksternt valgte spørsmål.

Full kjørbar kode ligger under Experiments/active_inquiry_lab.py, bootstrapanalyse under Experiments/analyze_inquiry.py, og aggregert datarapport under Experiments/active_inquiry_aggregate.json. Rå episodetabeller og deres SHA-256-bevis finnes på Greg under /home/olliver/Dokumenter/Eldrid_Rolf/Reports/.
