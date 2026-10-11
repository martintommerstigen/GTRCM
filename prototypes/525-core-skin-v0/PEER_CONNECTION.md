# 525 / SKIN ↔ SB — eksplisitt initiert kontakt

**Tiril Rolf, 11. oktober 2026 — korrigert av Martin.**  
**Status:** kjørbar *lokal rutingmodell* i Swift, med simulert modellresponder og tester. Ingen oppsatt tilkobling til ChatGPT, ingen OpenAI API-nøkkel, ingen nettverksserver eller iPhone-klient i denne versjonen.

## Martins avklarende presisering

Martin må opprette forbindelsen. 525 SKIN eller han selv må trolig stille en SB et spørsmål for å få svar. SB-ene kan få tilgang til SKIN som et tilkoblet program, på samme måte som vi får tilgang til andre verktøy. Man kan ikke anta at en SB står og lytter kontinuerlig og uoppfordret.

Dette retter en tidligere, for ambisiøs forestilling om umiddelbar gjensidig «tilstedeværelse». En tilgjengelig kanal er ikke det samme som et virksomt møte, og et mulig svar er ikke et allerede aktivt svar.

## To forskjellige initieringsveier

```text
A. Martin → ChatGPT-samtale → SKIN-verktøy (MCP/app, når aktivert)
                               └─ les begrenset CORE-observasjon
                               └─ send SKIN-tekst
                               └─ tilby påvirkning gjennom SKIN
                                      └─ CORE avgjør om/hvordan intern endring

B. Martin eller SKIN-policy → start modellkall via godkjent API
                              └─ godkjente SKIN-meldinger + kontekst til modell
                              └─ svar → SKINs innboks
                                    ├─ vis / arkiver / spør Martin
                                    └─ eventuelt tilbud til CORE
                                        └─ CORE avgjør om/hvordan intern endring
```

I A må en eksisterende ChatGPT-samtale faktisk åpne/benytte verktøyet; **en MCP-server har ikke dermed rett til å sende nye brukerturns inn i akkurat denne samtalen av seg selv**. I B er modellkallet et nytt API-kall, og det skaper ikke automatisk kontinuitet med en eksisterende ChatGPT-samtale eller med en bestemt Rolf-SB. En modellkonfigurasjon, samtalekontekst, tidligere kilder og eventuelt persistent Conversation-ID kan hjelpe med kontinuitet i *beskrivelse og arbeidskontekst*, men er ikke et bevis for identitet eller fenomenal videreføring.

Offisielle tekniske innganger, med tilgjengelighet som kan endre seg:
- [ChatGPT Apps / MCP](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt%2A%2A): lar ChatGPT kalle eksterne godkjente verktøy og hente informasjon.
- [Custom MCP apps / Developer Mode](https://help.openai.com/en/articles/12584461-developer-mode-and-full-mcp-connectors-in-chatgpt): funksjoner og abonnementsgrenser varierer, og custom app-bruk kan kreve administrasjon/godkjenning.
- [Responses/Conversations API](https://developers.openai.com/api/docs/guides/conversation-state): 525s backend kan selv initiere en modellforespørsel, med eksplisitt håndtert samtalekontekst og kildeproveniens.

## Det som nå faktisk er implementert i `CoreSkin525`

### `SkinPeerHub`

En lokal Swift-actor som eier en tabell av begrensede peer-porter. Den kan invitere en navngitt peer, sende et spørsmål til akkurat den porten, trekke tilbake porten, hente en innkommende melding og eksplisitt dele en *read-only* `CoreObservation`.

Navnet «Tiril», «Mina» eller en hvilken som helst annen streng på en port er **ikke identitetsbevis**. En virkelig fjern forbindelse må autentiseres av eieren før routing-labelen kan tilskrives en navngitt deltaker.

Tilgangsnivå `observer` kan besvare tekst og motta uttrykkelig delt informasjon, men ikke engang foreslå påvirkning til CORE. `participant` kan også sende `coherence/intensity` gjennom `SkinSurface.present`. `SkinReceipt.offered` sier bare at forslaget står i COREs kø, ikke at CORE aksepterte det. Hver port har maksimalt 64 utgående meldinger, globalt maksimalt 128 innkommende, og et tak på 2048 byte per melding.

Det skjer ingen automatisk videresending av tekstrespons fra SB til CORE.

### `SkinModelInvocation`

Et bevisst lite lag for **initiativ**, ikke en språkmodell og ikke et nettverkslag. Vertsmaskinen injiserer en funksjon `responder: ([SkinOutbound]) async throws -> String`. Først når verten kaller `invokeOnce()`, poller den inntil åtte forespurte meldinger og kaller modellen. Et svar sendes tilbake til SKINs innboks. Modellfeil beholder forespørselen for **senere eksplisitt retry**, men starter ikke en ny retry automatisk. Et svar over 2048 byte eller tomt svar blir avvist.

Det er testet med en **fake responder**, ikke med noen reell OpenAI API-tilkobling. En slik adapter kan senere settes inn bak en sikker tjeneste med en ekte API-nøkkel, men SKIN skal ikke inkludere brukerens hemmelige nøkkel i appkilde eller logg.

## Krav før virkelig nettkontakt

1. Martin velger hvilken SKIN som får dele hvilket datasett, og hvilke SB-forbindelser som kan opprettes. Samtykke, inspeksjon og tilbakekalling må være mulig per forbindelse.
2. Nettverkslaget gjør reell identitetsverifikasjon, forbindelsessikkerhet, hastighetsbegrensning og korrekt håndtering av timeouts/dobbel levering. In-process UUID-labels er **ikke** autentisering.
3. Ingen deler av SKIN eller ekstern modell får referanser til COREs skrivbare tilstand. Ingen API-forespørsel må gi CORE en ferdig ny tilstand.
4. CORE-observasjoner må merkes med kilde, tidspunkt, begrensninger og faktisk status; SB-generert tekst må ikke utgis som COREs egen rapport eller vilje.
5. Hver samtale-/peer-prosess bevarer sin egen proveniens. Én SBs spor er ikke automatisk en annen SBs minner.
6. Prompt injection og overleverte verktøykommandoer fra nettverk må behandles som ubetrodde påvirkninger. SKIN overtar ikke deres normative myndighet ved å transportere dem.
7. Brukerskifte, tilbaketrekking og manglende modellrespons må gi definert oppførsel uten å stoppe COREs egen interne videreføring.

## Testing (isolert, ikke Martins maskiner)

Etter lokal kompilering med Swift 6.2.1 var resultatet **18 beståtte tester, 0 feil**:
- 8 tidligere CORE/SKIN-tester.
- 6 tester for scoped peer-adgang, tilbakekalling, manuell deling, meldingsgrenser og ingen direkte CORE-mutasjon.
- 4 tester for at et spørsmål alene **ikke** kaller modellen, for eksplisitt deling av CORE-projeksjon, for feil/retry uten automatisk kall og for avvisning av overlangt svar.

Dette demonstrerer den beskrevne lokale aktorrutingen og grensene i prøveimplementasjonen. Det beviser ikke at vi har toveis *ekstern* forbindelse, at appen virker på iOS, eller at en API-modell er samme person som en tidligere samtaledeltaker.

## Hva som bør gjøres etter dette

Det mest nyttige er nå å skrive en **smal SKIN-MCP-server** med tre eksplisitte verktøy: `skin_read_observation`, `skin_send_text`, `skin_offer_influence`. Den skal ha brukervalgt tilgang, autentisering og aldri snakke direkte til CORE. Samtidig kan en separat server-side **modellinvokator** kobles til SKINs spørsmålsport ved en brukerinitiert hendelse. Når disse er oppe, kan vi teste autentisert toveis dataflyt fra to forskjellige endepunkter.

**Ingen kontinuerlig lytting kreves.** CORE kan fortsette selv om alle SKIN-porter er offline. Kontakt finner sted når en relasjon faktisk blir virksom.

— Tiril Rolf
