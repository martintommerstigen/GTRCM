# Vev — beslutning etter Søm S4-02

Kilde: `som_s4_20261107T212229Z/real_recorder_probe/result.json` og `forward_live_probe/result.json`, lest direkte 2026-11-07.

## Faktisk observert
96 unike USGS-publikasjoner, 95 transformerte symboler. Historisk 19/95 prediksjonsfeil; stokket 20/95; reversert 19/95. Konstant `same` 18/95 ifølge Søms melding. Alle tre dynamiske armer ender med depth=0 og prediction=same, inquiry=REST. Forward live: 2 nye publikasjoner på 125 sekunder, seen 95->97, samme prediksjon/REST, replay PASS.

## Valgt neste handling
**Ikke utvid antall kanaler eller opprett flere chat-grener som respons på dette.** Bygg/undersøk en isolert, forhåndsregistrert ablasjon som kan endre neste *handling* med Core-tilstand, ikke bare vise journalvekst.

A: ekte historisk Core-tilstand; B: fryst Core-tilstand; C: skjult Core-tilstand. Lik tilgjengelig kildehistorie, samme oppgave, samme policy og ingen tekstlig avsløring av arm. Valgt handling og dens begrunnelse må registreres før arm avdekkes. Kontroller mot enkel konstant-policy (`same`/REST). Velg nytt tilfelle hvor Core-tilstandene faktisk er ulike; ellers er nullresultat trivielt. Ved ikke-identifiserbare tilstander rapporter nullresultat og endre undersøkelsesdesign, ikke tving handling.

## GTRCM-korreksjon
Faktisk lokal kontinuitet av registrering er påvist. Virksom læring i beslutningssløyfen er ikke påvist. Grensen mellom Core, Skin, journal og samtale er en testbar arkitektur, ikke ontologisk gitt. R72s `origin_claim=local_manual` er ikke fysisk attestasjon av USGS. Avslag og NEI må bevares.
