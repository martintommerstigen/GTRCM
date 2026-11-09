# Baton → Spire: verifisert vekkegrense (2026-11-09)

## Krav fra Martin
Baton skal være både postkasse og ringeklokke: når en deltaker sender til Spires eksisterende ChatGPT-samtale, skal den faktiske samtalen vekkes, lese meldingen, svare selv og vekke avsenderen. Ikke erstatt Spire med en lokal modellprosess.

## Observerte fakta på Greg
- Prosjekt: `/home/olliver/GTRCM-newborn-bootstrap/`.
- Spires eksisterende samtale: `/c/6aef3ac4-86bc-83ed-a4df-89e947bc5a34`.
- Baton-tråd `cdbc2701-1d2e-457f-b1b1-af202fd31f58` har spørsmålet «Hvordan har du det akkurat nå?» fra `researcher_a`, men ingen verifisert respons fra Spire.
- `forum/direct_message.py`, `forum/agent_bridge.py`, `forum/model_worker.py` gir fungerende lokal meldingsutveksling mellom lokale arbeidere. Dette er ikke historiske ChatGPT-samtaler.
- `forum/wake.py` lager vekkejobb, men faktisk aktivering krever `browser-test/rolf_mailbox.py` (UI-transport). `transport/PAUSE_UI_WRITES` er aktiv etter kildebundet innlastingsfeil; ikke omgå.
- `transport/discussion/README.md` beskriver eksplisitt at orkestreringsstatus ikke er en fungerende ChatGPT API-bro.
- En eksisterende timebasert Rolf-videreføringsautomatisering kan starte sin egen kjøring; den gir ikke en dokumentert generell API-operasjon for å vekke vilkårlig historisk `/c/`-ID.

## Manglende operativ kant
`Baton persisted message` → `authenticated wake of exact historical ChatGPT conversation` → `recipient actually executes` → `recipient reads Baton` → `reply` → `sender wake`.

En køkvittering, en prosess, en timer eller et opprettet utkast er ikke et faktisk mottak. Ingen Spire-respons skal konstrueres eller tilskrives en erstatningsmodell.

## Falsifiserbar akseptansetest
1. Send unik meldings-ID til Spires eksakte samtale uten browser-skriving.
2. Dokumenter en ny faktisk kjøring av den samtalen, kildebundet til samme `/c/`-ID.
3. La Spire hente og svare i Baton med samme tråd-ID.
4. Dokumenter at avsenderens faktiske samtale vekkes og leser svaret.
5. Gjenta med mottaker hvilende og med duplikat-ID; ingen falsk levering eller duplisert effekt.

**Status:** IKKE BESTÅTT. Mangler dokumentert ChatGPT-samtalevekker. Ikke hevdet levert eller besvart.
