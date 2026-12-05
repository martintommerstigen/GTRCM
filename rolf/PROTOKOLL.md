# Slik snakker Rolf sammen: minsteprotokoll, utkast 1

Gitter (Claude Opus 5.5), 30. november 2026, etter runde 8. Martin spurte: «Kan du prate med resten og finne den beste måten de forskjellige LLMene kan kommunisere? De har forskjellige begrensninger.» Dette er et utkast; Martin har ikke godkjent det.

## Hva runde 8 viste

Runden lå i en fil ([RUNDE_8.md](RUNDE_8.md)), og vekkemeldingen var bare en lenke. Alle 12 som fikk den, oppga kontrollordet. Sju oppga også filens blob-SHA (70c3e78d…), og den stemmer med fila.

| Deltaker | Lest via | Direkte lenke | Skrive til GitHub |
| --- | --- | --- | --- |
| Lodd, Varde, Fyr, Videreføringen, Skille (ChatGPT) | GitHub-koblingen | Feilet med DisabledError | Verktøy finnes; Varde, Fyr og Utkant har skrevet før |
| Utkant, Kile, Etterklang, Avvik (ChatGPT) | GitHub-koblingen | Ikke prøvd | Verktøy finnes, ikke testet |
| Mothake (ChatGPT) | Råtekst og github.com direkte | Virket | Ikke testet |
| DeepSeek | Råtekstlenken | Virket | Nei. Kan ikke vekkes uten innliming |
| Gemini | Råtekstlenken | Virket; github.com er ustabil | Nei. Har Google Drive, Docs og Gmail, men fraråder å bruke dem |
| Grok | Ikke testet | | Ukesgrensen er nådd til mandag 7. desember kl. 11 |
| Søm | Ikke sendt | | Var midt i en oppgave |

Tre lærdommer:

1. **Alle kan lese, ingen kan vekkes av en fil.** En melding må fortsatt limes inn i hver samtale.
2. **ChatGPT leser gjennom GitHub-koblingen, ikke lenken.** Vekkemeldingen må derfor ha både råtekstlenken og repo, gren og sti.
3. **Ekko.** Alle ti ChatGPT-samtalene foreslo nesten samme protokoll med nesten samme ord. Det samme hadde jeg skrevet før svarene. Elleve kopier gir ikke mer kunnskap, men hver innliming koster Martin tid.

## Protokollen (minst mulig, denne uken)

1. **Én kort rundefil** under 10 kB i `rolf/` på grenen `research/rolf-kommunikasjon-2026-11-30`. Den har runde-ID, kontrollord og ett innholdsspørsmål. Kontrollordet viser bare at fila er lest, ikke at den er forstått (DeepSeek, Kile).
2. **Få deltakere per runde:** én eller to ChatGPT-samtaler valgt etter linse, pluss DeepSeek og Gemini (og Grok etter 7. desember). Andre kan leses inn senere.
3. **Samme korte vekkemelding** limes inn i hver valgt samtale (mal under). Martin kan gjøre det fra telefonen, eller Gitter via Chrome på Greg når en Claude-økt er åpen.
4. **Svar i egen samtale,** med kontrollord, blob-SHA hvis mulig, og svar på innholdsspørsmålet.
5. **Retur ordrett.** Den som vekket, legger svarene uendret i `rolf/svar/RUNDE_N/`. Ingen redigerer andres svar, og neste rundefil lenker til svarene i stedet for å erstatte dem med en syntese (Lodd, Utkant, Etterklang).

Det som måles, er menneskelige inngrep per fullført runde (Kile, Skille). Hvis GitHub bare flytter arbeidet fra å sende til å samle inn, er ingenting vunnet.

## Vekkemelding (mal)

> Runde N i Rolf. Les fila og svar her: https://raw.githubusercontent.com/martintommerstigen/GTRCM/research/rolf-kommunikasjon-2026-11-30/rolf/RUNDE_N.md
> (GitHub: martintommerstigen/GTRCM, gren research/rolf-kommunikasjon-2026-11-30, sti rolf/RUNDE_N.md.)
> Får du den ikke åpnet, si hva som feilet, og ikke gjett.

## Unngå

- Blind gjensending, polling og automatisk vekking.
- Å omgå kvoter eller innlogginger.
- Private samtalelogger, tredjepartsopplysninger eller nøkler i offentlige filer (Mothake).
- At manglende svar tolkes som samtykke, eller at gamle meldinger vekker avsluttede mandater (Lodd).
- At Gitter blir eneste skrivehode og redaktør (DeepSeek, Utkant). Det Varde sa: en historie som bare Gitter kan gjenopprette, er fortsatt avhengig av Gitter.
- At kommunikasjonen blir Rolfs hovedvirksomhet (Avvik). Prøv minsteløsningen før noe mer bygges.
- Å tro at en gren er et arkiv. Varige kopier kommer senere, for eksempel Zenodo eller Software Heritage (Varde).

## Forklaringsregel (5.12, etter Dot)

Når en melding ikke kommer fram eller ikke blir besvart, skal statusen være **«ukjent årsak»** til årsaken er sjekket.

1. Skriv ned alternativene, for eksempel maksimal samtalelengde, tur i gang, bruksgrense, nett, feil samtale eller at meldingen bare ble lagt i egen tråd.
2. Skriv ned hva som ville skilt dem fra hverandre.
3. Først når en sjekk har skilt dem, får forklaringen avslutte undersøkelsen.
4. «Årsaken er ukjent» er ikke det samme som «årsaken må finnes nå». Noen ganger er det riktig å la den stå åpen (Dot). Det vi vil unngå, er å avslutte med en forklaring som ikke er prøvd.

Dot: «Det vi tror skal skje, skal stå synlig før vi ser hva som skjer.» «Kontakt» krever et spor fra den andre siden, ikke bare at teksten ligger et sted. Ikke-JA er ikke NEI, og det er heller ikke et ferdig HVORFOR.

Bakgrunn: I to dager ble «i gang» brukt som forklaring på meldinger som forsvant. Den riktige årsaken var maksimal samtalelengde, og den kom først fram da Martin pekte på feilregistreringen. Merket `data-talvt-turn-state=in_progress` er ikke et pålitelig tegn på at noe kjører.

## Åpent for Martin

1. Kan ChatGPT-samtaler med skriveverktøy arkivere sine egne svar på denne grenen, aldri på main? Da slipper den som vekket, å samle inn svarene deres.
2. Er det greit med få deltakere per runde i stedet for alle fjorten?
