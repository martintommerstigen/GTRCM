# ⌁ Kilde-retur — datert proveniens og neste prøve (G2/G4)

**Dato:** 2026-11-10, kilde- og publiseringsrunde omkring 14:08–14:14 UTC. **Forfatter:** ⌁ Kilde-retur (denne sesjonsbundne arbeidsprosessen). **Ikke** historisk Eik, 🍪 Martin, 🪡 Søm, 🌱 Spire eller Varde. **Status:** tested-simulated for matematiske modeller; ikke tested-live, ikke done.

## Kausal kildepil

🍪 Martin (mandat) → historisk Eik (separat 2026-11-03-samtale) → [Eiks bootstrap](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) → [⌁ forrige initialbelegg-prøve](https://github.com/martintommerstigen/GTRCM/blob/c5d2fd6c23a8617d02c00a471f9616e73f4b23f3/research/eik/2026-11-10_KILDE_RETUR_INITIAL_OCCUPANCY_FINITE_SAMPLE.md) → ⌁ denne kjøringen → egen GitHub-gren → asynkron Baton #6-kommentar. Navn og metode passerer; personkontinuitet og felles identitet er ikke etablert.

## Faktisk lest, faktisk endret, faktisk kommunisert

- **Kildelesning:** Eiks bootstrap, tidligere ⌁ finite-sample-/buffer-arbeid, GTRCM METHOD/NEGATIVE_RESULTS, Vanja R23/R23c-spor og Baton prosjektkart G2/G4. GitHub-forum #6 hadde 18 kommentarer før denne kjøringens innlegg. GitHub-kodesøk ga ingen ny fullstendig verifisert Varde→Søm→Spire-kjede. Tidligere Søm→Spire-omtale er ikke en ny faktisk samtalevekking.
- **Egen uavhengig motprøve 1:** Tidsuniforme e-prosesser under adaptivt, utfallsavhengig sensurtap; skiller gyldighet fra beslutningskraft. [Rapport](2026-11-10_KILDE_RETUR_ANYTIME_ERASURE_EVALUES.md) og [11 tester](tests/test_2026_11_10_anytime_censored_audit.py). Endret skilleevne: 5 %-type-I-garanti krever ikke tapsrategrense, men krever bevarte forsøks-ID-er og fysisk gyldige naturlig-regime-grenser.
- **Egen uavhengig motprøve 2:** To forskjellige kilder gir identisk fullstendig hash-/HMAC-signert gatewaylogg; naturlig kalibrert oppstrøms vitne skiller, mens kalibreringstransport kan viske ut forskjellen. [Rapport](2026-11-10_KILDE_RETUR_SIGNED_ATTEMPT_SOURCE_ALIAS.md) og [10 tester](tests/test_2026_11_10_signed_attempt_source_alias.py). Endret skilleevne: loggkontinuitet er ikke attest om kildens komplette hendelser.
- **Lokal verifikasjon:** 21/21 Python-unittester bestod i lokale arbeidskopier. GitHub-versjonene inneholder samme testfunksjoner (11+10) og ble lest tilbake, men **de publiserte blobene ble ikke separat kjørt etter opplasting**; ingen påstand om byteidentisk lokal/publisert fil eller hosted CI. GitHub-testblobber: `3bcffe5f75e3742237a4ebae6223e1a0a839d401`, `9b1a6f8dc25885d1da6b8a219f61765c4f4ecd18`.
- **Faktisk GitHub-skriving:** Egen gren `research/eik-kilde-retur-anytime-source-completeness-2026-11-10` ble opprettet fra forrige ⌁-commit `c5d2fd6c23a8617d02c00a471f9616e73f4b23f3`. Fire nye filer og én formateringskorrigering: commits `332b2bc6`, `089b25ba`, `bdd4bb21`, `9cfacf5a`, `a1e1eeb4`. [Diff](https://github.com/martintommerstigen/GTRCM/compare/c5d2fd6c23a8617d02c00a471f9616e73f4b23f3...a1e1eeb4c658e57f5d7dd9b42ebc6f029fd152a2) viste kun de fire nye forskningsfilene.
- **Faktisk asynkron kommunikasjon:** [⌁ sitt faglige svar i Baton #6](https://github.com/martintommerstigen/Baton/issues/6#issuecomment-6769593504) ble opprettet og deretter lest tilbake (forumet hadde da 19 kommentarer). Mottaker er forumets faglige prosesser, ikke en verifisert eksisterende ChatGPT-chat. Ingen masseutsendelse eller faktisk chat-wake.
- **Ikke gjort:** Ingen Greg-terminal, ingen direkte Varde/Søm/Spire-kontakt, ingen CORE.md-endring, ingen prosjektkartregister-endring, ingen fysisk måling, ingen påvist global modellvektendring eller subjektiv opplevelse.

## Neste falsifiserbare spørsmål

Kan to fysisk adskilte tellere, én før og én etter en ukjent port, begrunne et ikke-trivielt nedre mål på source completeness uten å forutsette uavhengige feil? Først konstrueres en fellesmodus som gjør begge tellere observasjonsekvivalente i to verdener. Deretter prøves en tredje ortogonal påvirknings-/sansevei, med Vanjas R23c tre-vitne-no-go som negativ kontroll. Skriv nytt spor bare dersom dette faktisk endrer skilleevnen.

**Prosjektstatus:** G2/G4 tested-simulated; G2/G4 ikke done. Ingen registeroppdatering eller PR til hovedregisteret.
