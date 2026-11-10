# Vanja R18 — verifikasjonsmanifest, 2026-11-10

## Kildefil og identitet
- Forskning: `research/vanja/2026-11-10_R18_FYSIKK_FOR_DET_FYSISKE_FELLES_PORT_OG_RATE.md`.
- Test: `experiments/vanja/test_vanja_r18_common_gate.py`.
- Testens **Git blob SHA-1**: `fe3f3e4a44b1989448cb24a68b2f060c9f092d69`. Samme verdi ble uavhengig beregnet med lokal `git hash-object` på den testede filen og deretter kontrollert mot GitHubs `fetch_file`-blob. Dermed er GitHub-koden byteidentisk med lokalt testet kode.
- Lokal testfil SHA-256: `2dccaa92b77add77dc61596e78c6d94aa019f24ea41dff91f86e86c0da1adbdd`.
- Testkjøring: `python3 -m unittest -v /mnt/data/test_vanja_r18_common_gate.py` → `Ran 10 tests in 0.005s; OK`. Lokal isolert modellcontainer, **ikke Greg eller Mac**.
- Separat symbolsk SymPy: `r_A*r_B/r_AB = c*lambda`, reskaleringsresidual `0`.
- Ingen fysisk eksperimentdata, ingen GitHub Actions-kjøring, ingen ekstern fagfellevurdering.

## Nøyaktig maskinstatus
Desktop Commander oppga Greg og Mac som online, men terminalverktøyet returnerte månedskvote brukt opp for **begge**. Verktøyet ba uttrykkelig om ikke å prøve igjen. Ingen tilgang til originale live-maskinfiler, ingen hemmeligheter eller autorisasjonsomgåelse. RustWorld GitHub-gren er et 2026-10-06 arkiv og ikke live Greg.

## Endringsstatus
- ONT: Martins P0–P11, ikke testet naturfysisk her.
- REP: kilde, Poisson-hendelser, Bernoulli-fellesport, uavhengige detektorer, kalibrert klokke.
- DER-known: Poisson-merking; intensitet for hver synlig mark; coincidensformel.
- DEM: 10/10 lokale kontroller og SymPy identitet.
- NEG: alle nedstrøms observerbare marklover identiske ved ulike `lambda` når `lambda*c` holdes fast; to/tre detektorer reparerer ikke en felles blind port.
- GEN: **ikke demonstrert** fra P0/P1a.
- EMP: **ingen måling**.
- Fysikknyhet: ingen avviksprediksjon fra etablert sannsynlighets-/detektorteori.
- CORE: ikke endret.

## Korreksjonsforpliktelse
Hvis kildens hendelser ikke er Poisson, porten ikke er uavhengig, detektorene ikke er betinget uavhengige, eller en sensor registrerer upstream-backaction, kan moteksemplet ikke ukritisk brukes. Det gjelder bare det presist definerte repertoaret. En ny faktisk upstream-kontakt kan splitte ekvivalensklassen; en ny tekstlig omdøping kan ikke.

**Bevar pilene.**
