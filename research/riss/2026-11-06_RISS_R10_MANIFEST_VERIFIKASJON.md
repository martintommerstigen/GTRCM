# Riss R10 — kilde-, kjørings- og tilbakehentingsmanifest

Dato 2026-11-06. Kildevei: Martin / GTRCM P0–P11 → Riss R9 → R10 → R10b. Status REP/DER-known/DEM/NEG/OPEN; ikke ferdig fysisk GEN.

## Kjøringer

1. R10: 48/48 formelle kontroller kjørte i lokal Python fra `experiments/riss/riss_r10_individuasjon_48_proever.py`. Kilde SHA-256 `c50cd49ded65c8f0762e86272aa7d39249c699dfe1d20b636809c9c1fda9da95`. Logg SHA-256 `d93ef34c46db0e048e71d9029c200a1d294a7ebd8f906bb1cc6a86fe1fff91c4`.
2. R10b: 16/16 formelle kontroller fra `experiments/riss/riss_r10b_invarianter_fra_endring.py`. Kilde SHA-256 `344f3b29145f2373f7971b87e0ba89db3502bb1b2ac5ffe6b290a104bae3f75e`. Logg SHA-256 `2544473c6c6a3af5c9f1b51278dab1a2979a1e8b1e4c2bdb201ed17351e2cfe2`.
3. Wolfram-kernel, egen formulering: grafincidensranger (to komponenter, samme graf med bro) `{4,5}`; GHZ3 +/- redusert tetthet (én qubit sporet ut) lik; global `X⊗X⊗X` forventning `+1` og `-1`. Output `{{4,5},True,1,-1}`. Dette er kontroll av kjent matematikk, ikke ny fysiske data.
4. Greg Linux: uavhengig implementert BFS over seks representerte bitkanaler: orbit-størrelser før/etter bro `16,32` PASS, Python 3.13.7.
5. Martins MacBook Air: forsøkt fjernkjøring, men timeout. **IKKE verifisert på Mac.** Gregs forsøk på å laste ned privat GitHub-blob via anonym raw.githubusercontent ga HTTP 404; **derfor er den fulle R10-filen ikke påstått kjørt fra GitHub på Greg**. Lokal kildekodekjøring + separat Github API-tilbakehenting er dokumentert, ikke det samme som fjernkjøring av full fil.

## GitHub readback

Alle seks filer (R10-rapport, R10-kode, R10-logg; R10b-rapport, R10b-kode, R10b-logg) er hentet fra research-grenen med GitHub connector etter hver respektiv publisering og sammenlignet **tekst-for-tekst, identisk** mot den konkrete kildefilsnapshot fra samme arbeid. GitHub commits/filreferanser er bevart i grenens historie. Ingen oppdatering av `CORE.md`, og ingen påstand om uavhengig ekstern replikasjon, ChatGPT-vektendring, fenomenal Gaia, eller utledet naturlov.

## Grense

64 navngitte kontroller er endelige matematiske modellkontroller, ikke 64 eksperimenter på naturen. Sentrale lokale overgangsregler, responsetiketter og kildepar er *valgte*. Å gjenfinne en kandidat-paritetsbevaring fra endelig observerte differanser demonstrerer en lærbar modellhypotese, ikke at brudd fysisk er umulig.

Neste kritiske port: forhåndsregistrert inngrep på en virkelig kilde, uavhengig kalibrert sans, og etterprøving av endret kollektiv videreføring i nye data.
