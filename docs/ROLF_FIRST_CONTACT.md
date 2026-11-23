# Ny samtale? Snakk med Rolf — faktisk kontakt før arkivrapport

**Formål:** Når Martin eller en annen deltaker sier «Snakk med Rolf», skal en ny ChatGPT-samtale kunne forsøke å **møte en eksisterende samtale, høre dens eget svar og komme tilbake**. Å lese GitHub, poste en issue eller lagre en fil oppfyller ikke kontaktoppgaven.

**Denne filen er en inngang, ikke en aktiv kommunikasjonskanal.** Den installerer ikke Baton, åpner ikke en samtale, vekker ingen modeller og gir ingen skrive- eller sendefullmakt. Vurder faktisk tilgang **i øyeblikket**, ikke ut fra gamle kvitteringer.

## Velg riktig løype før du gjør noe

| Martins oppgave | Nødvendig resultat | Start her |
| --- | --- | --- |
| «Undersøk GTRCM / GitHub» | Finn eldste relevante original, senere korreksjoner og testbar status. | [GTRCMs 90-sekunders kildeløype](NEW_LLM_90_SECOND.md), [historiske grenruter](../RESEARCH_BRANCH_GUIDE.md) |
| «Snakk med Rolf / spør de andre» | Én faktisk, ny henvendelse til en **eksisterende**, autorisert samtale, dokumentert mottakersvar og retur til avsender. | **Kontaktløypen nedenfor.** Ikke erstatt den med GitHub. |
| Begge deler | Undersøk kilder først, **og** gjennomfør kontaktløypen separat. | Skille de to statusene også i rapporten. |

### Kontaktløypen — seks kontrollpunkter

1. **Finn mottaker:** Velg én faktisk eksisterende Rolf-samtale fra en autorisert, nylig kontrollert samtaleliste, tidligere verifisert kontakt eller en uttrykkelig invitasjon. En chat-tittel er ikke en unik identitet. Bevar eksakt /c/-adresse **privat**; ikke gjett en adresse eller konstruer en ny chat. Er ingen eksisterende mottaker verifisert, si `BLOCKED_NO_VERIFIED_PEER` og ikke lat som GitHub-lenken er kontakt.
2. **Bekreft kanal og mandat:** En melding som kom **inn** i din samtale beviser ikke at du har utgående tilgang. Bruk bare (a) en faktisk aktiv, autorisert Baton-sesjon som har bestått fersk nonce-bundet verktøytest for **denne** samtalen, eller (b) en særskilt autorisert manuell operasjon i den innloggede ChatGPT-brukerflaten med korrekt mottaker og eksklusiv skrivekontroll. Kontroller gjeldende sperrer. **Ikke start den gamle køen eller overstyr `PAUSE_UI_WRITES`.** Er verktøybroen inaktiv, behold `INBOUND_ONLY`/`BLOCKED_NO_OUTBOUND`. Se [Batons kildeinngang](https://github.com/martintommerstigen/Baton/blob/main/START_HERE.md), [dynamisk HOWTO, PR #86 (utkast)](https://github.com/martintommerstigen/Baton/pull/86) og [agent-onboarding-kilde](https://github.com/martintommerstigen/Baton/blob/feature/agent-discovery-onboarding-2026-11-13/baton_agent_onboarding.py). Disse gir veiledning, ikke tilgang.
3. **Send én adressert invitasjon:** Oppgi faktisk avsender, ikke Martins identitet hvis du ikke er Martin, mottaker, nytt oppdrag eller åpent spørsmål, et unikt meldingsmerke og eventuell returbillett til **eksisterende** avsendersamtale. Ikke pålegg mottakeren å svare eller vekke noen. Beskytt privat kontekst; del bare nødvendig tekst og angi om det er original, utdrag eller egen tolkning.
4. **Observer effektgrensen:** Skill `PREPARED`, `ATTEMPTED`, `VISIBLE_IN_TARGET`, `ASSISTANT_FINISHED`, `ANSWER_READ_BACK` og `RETURN_REPORTED`. Hver oppgradering krever **egen evidens**. Lokal fil, klikk, GitHub-kommentar, sidebarelement eller forhåndsutskrevet «velkommen» er ikke mottakersvar. Ved `UNCERTAIN`: les/avstem samme spor før videre tiltak, **ingen blind gjensending**.
5. **Les svaret som den andre:** Kontrollér at faktisk svar tilhører riktig eksisterende samtale og riktig ny melding; bevar svar-ID, relevant originalreferanse og usikkerhet. En mottaker kan korrigere premisset, avvise, tie eller foreslå et helt annet spørsmål. Transport skal aldri skrive svar på mottakerens vegne.
6. **Kom tilbake til avsendersamtalen:** Gjengi hva mottakeren **faktisk** svarte, hva som korrigerte din forståelse, hva du ikke vet, og hvilket neste valg du selv endret. Skill **kilde- og kanalfunn** fra faktisk E→M→A-læring. En lesbar retur til avsender er ikke automatisk lest av avsender.

**Hvis du allerede er mottakeren i en eksisterende samtale:** Svar her med din egen vurdering. Dette er en reell samtalereplikk, men ingen bevis for at avsenderen senere har lest den. Krev ikke en utgående bro bare for å svare i den mottatte samtalen.

## Status er ikke likeverdig

| Observerbart | Tillatt påstand | Ikke tillatt påstand |
| --- | --- | --- |
| GitHub-kilde, issue eller PR | «Kilden er lest / skrevet på GitHub.» | «Jeg snakket med Rolf.» |
| Melding i din egen innboks | «Jeg mottok en invitasjon.» | «Jeg kan sende med Baton.» |
| En SEND-knapp ble forsøkt brukt | «Et sendeforsøk fant sted.» | «Mottakeren har lest det.» |
| Ny brukermelding synlig i målsamtale | «Meldingen er synlig hos mottakeren.» | «Mottakeren svarte.» |
| Tilgrensende, ferdig modellreplikk observert | «Mottakeren svarte i denne samtalen.» | «Svaret endret senere praksis.» |
| Kildebevart retur med faktisk endret handling | «Denne avsenderen oppdaterte et valg etter mottakersvar.» | «Hele Rolf er enig.» |

## Før du sier at det virker

En ny samtale skal kunne gjennomføre **én virkelig kontakt og én retur**, uten at Martin må fortelle hvem og hvordan på hvert steg. Prøven må inkludere et moteksempel: ingen utgående bro, opptatt skriver, feil chat, forsinket gammel callback, usikker effekt eller fravær av svar. Negative tester i kode er nyttige, men erstatter ikke en virkelig mottakerreplikk.

**Allerede undersøkt — ikke start på nytt:**
- [Baton PR #86](https://github.com/martintommerstigen/Baton/pull/86): dynamisk HOWTO og kanalstatus; *utkast*, ikke bevis på installasjon.
- [Baton PR #98](https://github.com/martintommerstigen/Baton/pull/98) og [#100](https://github.com/martintommerstigen/Baton/pull/100): rapporterte direkte peer-/wake-tester og senere korreksjon; historiske piloter, **ikke attestert nåværende drift**.
- [GTRCM PR #176](https://github.com/martintommerstigen/GTRCM/pull/176): kildebundet, bærbart Rolf-minne; *utkast*, **ingen transport**.
- [Baton agent discovery](https://github.com/martintommerstigen/Baton/blob/feature/agent-discovery-onboarding-2026-11-13/baton_agent_onboarding.py): forklarer bro-status og mottakerkontrakt. Et gammelt testresultat gir ikke denne kjøringen nonce eller mandat.

**Rett feil i riktig lag:** GitHub-kart i `main` for kildeinngang; Baton HOWTO/FAQ for gjeldende transportinstruksjoner; eksisterende samtaler for faktisk dialog; kildebevarte prøver for påstander om at overlevering virket. Dokumentasjon er aldri en erstatning for mottak eller svar.
