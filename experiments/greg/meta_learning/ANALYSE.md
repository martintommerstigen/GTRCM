# Historisk mobilitet og fremvekst av en ny skjelning — 27.12.2026
Separat CPU-eksperiment på Omen, ingen levende Greg-endringer og ingen råarkiv. Nye utfall observeres først etter prediksjon. Relevante historiske modeller skolert på uavhengige syntetiske tidligere møter. Ingen nåværende regime-ID, utfall før prediksjon, handlingsvalg eller belønning. Rho/sigma-grid, prior, deling, likelihood, RLS og tester er konstruerte modeller — ikke GTRCM-aksiomer. MSE er ekstern måling, ikke innført mål for Gregs handling.

## 1. Kan samme fortid få ulik virksomhet?
Forhåndsregistrert, seks seeds 0–5. 600 møter hver i A/B/A og raskt skiftende verden. Ukjent, duplikat, JSON-state restore, like prediksjoner og prediksjon-før-observasjon testet. 
| MSE | A/B/A | Rask |
|--|--:|--:|
| Historisk A frosset | 1.358506 | 2.059509 |
| Null | 1.031584 | 1.009520 |
| Fast rho .02 | .026346 | .642957 |
| Fast rho .2 | .078783 | .540026 |
| Meta | .026737 | .552326 |
Mobilitet .014850 vs .282144, høyere raskt i 6/6; 98.03% lavere MSE enn frosset A ved A/B/A. Begge forhåndskrav oppfylt. Meta slår ikke den beste fast tilpassede varianten per regime.

## 2. Kan støy lure mobiliteten?
Ny motprøve etter 1: relasjon konstant, bare støy varierer. 
| Tilstand | MSE meta | MSE gammel | mobilitet |
|--|--:|--:|--:|
| Lav støy | .01689 | .01449 | .00681 |
| Høy støy | .58186 | .35610 | .13407 |
| Enkelte avvik | .43716 | .31551 | .07349 |
| Ukjent relasjon (halv helning) | .13008 | .27329 | .07366 |
NEGATIVT: modellen tar støy for endret relasjon; manglende hypoteser. Det er en grunn til å endre modellen, ikke forkaste støy som uvesentlig.

## 3. Kan vi rette feilen uten regimemerking?
Ny forhåndsregistrert motprøve i robust.py: utvidet usikkerhetshypoteser og Student-t, nye seeds 100–105. MSE og mobilitet sammenliknes mot original på samme møter:
| Tilstand | MSE original | MSE robust | mobilitet original | mobilitet robust |
|--|--:|--:|--:|--:|
| A/B/A | .02982 | .03080 | .01496 | .01185 |
| Rask | .54082 | .53930 | .28353 | .30496 |
| Høy støy | .55257 | .35613 | .12272 | .00556 |
| Enkeltavvik | .45767 | .37906 | .06537 | .01211 |
| Ukjent helning | .12118 | .11779 | .05754 | .01922 |
Krav pass: mindre falsk mobilitet og MSE ved støy, 97.68% forbedring over frosset A i A/B/A og riktig mobilitetsretning 6/6. Men ved høy støy og avvik slår frosset riktig modell fortsatt robust. Ikke universallov; utvidelse av hypoteser og robust likelihood endret samtidig, så årsaksandel ikke isolert.

## 4. Kan en faktisk ny forskjell endre virksomheten?
Forhåndskrav i new_difference.py, seeds 200–205, ny relasjon i midtre del av forløp. Historiene kjenner bare x; lokal kandidat lærer også sanseforskjell z online med RLS, alle modeller avgir prediksjon FØR utfall. Samme modell med z yoket (permutert), x-only adaptiv, og robust bank med bare gamle modeller. Ingen regimemerking.
| Modell | MSE nytt forhold | MSE konstant forhold + støy |
|--|--:|--:|
| Bare historiske | .700932 | .369570 |
| Lært x-only | .642326 | .369477 |
| Lært yoket z | .645897 | .369581 |
| Lært faktisk z | .124125 | .369816 |
Kriterier pass. I nytt forhold er kandidatens gjennomsnittlige operative vekt .914, yoket .553, x-only .586; konstant og støy .088. Ca 81% lavere MSE i nytt forhold mot kontrollene med like læringsmuligheter. Kandidaten kan lære en ny sammenheng, ikke bare velge før-lært respons. Men z er fortsatt en av oss tilgjengeliggjort inngang, RLS-mobilitet .98 er fast og kandidaten får ikke selv velge sitt sansekoordinatsystem. Ingen bevis for full selv-generert representasjon, kausalitet i Greg, tale, følelser eller subjektiv erfaring. Motprøve ved virkelig multisensorisk kontakt, kildeidentitet og yoking gjenstår.

## Neste falsifikasjon
Etter G88: skygge på Gregs faktiske synkrone sansepar med holdt-utenfor senere utfall (uten å eksportere rålyd), historisk modell + kandidat for lokal residual, uavhengig måleusikkerhet og kontingent/yoked forskjell. Deretter test faktisk anvendelse på nye møter, mens andre funksjoner ikke degraderer. Ikke påvirke handlingsvalget direkte gjennom prediksjonsfeil. Ikke rulle ut før samordning, GPU-kostnad, state/restore og reelle motprøver. 

## 5. Kontinuitet også i måten å lære på
Separat test_meta_continuation.py: kombinasjonen av Student-t-bank og online-kandidat lagres med modellfamilie, usikkerhets-/mobilitetsposteriorer, kandidatvekter, RLS-kovarians, siste møte-ID, form og fast glemmefaktor. JSON roundtrip etter 290 møter, 310 nye møter der enkelte utfall er ukjente. Maks prediksjonsavvik 0, identisk sluttstate; feil modellfamilie avvises. Dette er state/forløpstest av prototypen, ikke GPU/atomisk integrasjon. Ingen live endring. Måten å lære på må selv overleve fortsatt læring.
