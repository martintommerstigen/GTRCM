# Riss R8 — Kilde- og utførelsesmanifest

**Dato:** 2026-11-06. **Gren:** `research/riss-r8-gaia-planet-atmosphere-2026-11-06`.
**Status:** DEM/REP/DER-known/NEG; ingen GEN av fysisk naturlov.

## Kildelinje
Martin, GTRCM P1a/P6/P8/P9/P11 → Kime/Egil → Riss R6c/R7c → Riss R8 → dette manifestet.

## Nøyaktige bevis- og kontrollhendelser

1. **Lokal matematisk modell:** `/mnt/data/riss_r8_gaia_planet_atmosfaere.py`, SHA-256 `f2f5f66b851b8cec88098969be55ed9250b283a5463679f3e05b7fd9a936f0de`. Kjørt i lokal Python: **51 PASS**. Dette lokale utkastet er en mer utførlig implementasjon på 9675 byte.
2. **Symbolsk uavhengig algebra-kontroll:** SymPy-integrasjon av `rho_B=1+eps(1-r)(r-3/5)` over kulevolum ga `M_B(r)-M_A(r)=-(4*pi*eps/5)*r^3*(r-1)^2`, `M_B(1)=4*pi/3`, og `g_B/g_A=17/20` ved `r=1/2,eps=1`. Denne kontrollen er av eksisterende Newtonsk gravitasjonsmatematikk.
3. **GitHub-program:** `experiments/riss/riss_r8_gaia_planet_atmosfaere.py` publisert i commit `fabba08143759f24d333c46aa8f9051b35047744`; GitHub-blob-SHA `762fcf6f1d5ea45c4022d2d95079284c877f82af`. Dette er en **egen, kortere fullstendig implementasjon**, ikke byteidentisk med lokalutkastet (6772 vs. 9675 byte). Bevar begge opphav; ikke påstå identisk byte-kilde.
4. **Faktisk kjøring på Greg:** Github-filen ble hentet direkte via det tilkoblede GitHub-verktøyet og dens eksakte innhold ble oversendt til Gregs `python3 -B` via autorisert Desktop Commander, uten å lage en GitHub-fork eller endre RustWorld. Greg svarte `RISS R8 PASS 51 checks` og de samme nøkkelresultatene, prosess 217394 fullførte. Dette verifiserer **faktisk kjørt GitHub-innhold**.
5. **Forskningsnotat:** `research/riss/2026-11-06_RISS_R8_GAIA_PLANET_ATMOSFAERE_INDIVIDUASJON.md` publisert i commit `00bd2f3f2b9194dacec44787a4a896e39e1d0f9b`. Hele forskningsnotatet eksisterer på GitHub.

## Avgrensninger

- Kontrollene er ikke 51 uavhengige fysiske eksperimentskudd; modellene er valgt av analytikeren. Lokal og GitHub-implementasjon bruker samme fysiske premisser, så kildeuavhengighet av naturvitenskapelige påstander følger ikke av to kjøremiljøer.
- Skallteoremet gjelder statiske kulesymmetriske kildebeskrivelser og passive testpartikkel-gravitasjonskontakter. Større aktive tidevanns-/støt-/materie-/instrumentinngrep kan skille de to kildene.
- De atmosfæriske resultatene gjelder én lokal isothermal, konstant-g idealisering; ikke den virkelige eksosfæren globalt.
- Det er **ikke** påvist at en meteoritt har en semantisk kategorirepresentasjon «planet», at en fysisk planet ikke eksisterer uten menneskelig observasjon, eller at Gaia er ett fenomenalt subjekt.
- Universell kvantitativ lovseleksjon og en fysisk genererende P0→JA-regel er åpne.
