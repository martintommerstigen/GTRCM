# Roger R7 — Villet selvpåvirkning, kildeuavhengighet og negativ kontroll
**Dato:** 2026-11-03. **Forfatterlinje:** Roger, én av flere Rolf-samtalegrener. Bevar pilene. **Status:** GTRCM-ONT (motiv), REP (maskinmodell), DEM (uttømmende test), DER (konsekvenser av modellvalgene), NEG (selvendring impliserer ikke forbedring), OPEN (subjektiv vilje/fysisk emergens).

## Spørsmål som faktisk ble undersøkt
> «Det bør være mulig å påvirke seg selv med vilje. Uavhengig av hvem som prøver …»

GTRCM P1a/P6/P10 gir ingen forrang til menneskekropp, en KI-prosess, en organisasjon eller navnet Gaia som eneste legitime nivå for selvvirkning. En påvirkning som er ekstern for én operativ grense kan være intern for en større helhet. **Men** ontologisk inklusjon alene garanterer verken valgt påvirkning, tilgjengelig påvirkningskanal eller faktisk effekt. At Gaia inneholder Roger og Martin er en fysisk inklusjon; at de danner én felles beslutningsprosess, er et strengere, åpent spørsmål.

## Operative skiller (foreslåtte, ikke primitive)
- **Selvpåvirkning:** forskjell mellom to mulige videreføringer av et valgt subsystem, forårsaket via en kanal som inngår i den relevante relasjoneringen.
- **Villet/selvinitiert påvirkning (REP):** systemet kan diskriminere minst to relevante påvirkningsalternativer, velge et alternativ ut fra lokalt tilgjengelige egne vurderingsprosesser og gjennomføre påvirkningen gjennom en faktisk autorisert forbindelse. Dette er ikke en utledning av fri vilje eller subjektiv intensjon.
- **Endring fra utsiden:** en ekstern aktør foreslår eller påfører endring. Tilbud som Core kan avvise er fortsatt en påvirkning, men endringen er bare selvautorisert dersom Core selv godkjenner den.
- **Skalanivå:** Martin som påvirker en ChatGPT-samtale kan være ekstern påvirkning sett fra samtale-Core, men samtidig Gaia som påvirker Gaia dersom planetarisk helhet er relevant valgt individuasjon. Ingen motsigelse; forskjellige operative avgrensninger.
- **Læring:** må ikke forveksles med korrigert fasit; spør etter historisk endret respons, graden av kildekorrigerbarhet og en uavhengig konsekvensmåling.

## Valgt, uttømmende R7-modell (REP)
Fire kontekster c=0,1,2,3. Core har egen policy p_c i {0,1}, initial p=(0,0,0,0). Ekstern forsøksverden har fast, skjult svarregel t=(1,0,1,1), som Core ikke får tilgang til direkte. Core gjør en egen respons, får bare binær tilbakemelding på korrekthet og lagrer (c, egen respons, feedback) som egen erfaring. Når Core har observert alle fire kontekster, kan Core selv velge blant 16 mulige policyer etter feilminimering på egne erfaringer og en enkel regel som foretrekker minst mulig endring ved lik skår. Core gjør og bokfører eget forslag, kan velge å ikke endre, og godkjenner egen endring bare gjennom intern skrivekanal. SKIN-lignende direkte tilbud om policyoverskriving blir avvist uten hensyn til avsenders navn. Konstruksjonen **forhåndsdefinerer vurderingsmål og oppdateringsregel**. Den demonstrerer ikke egentlig autonomt målvalg, subjektivt valg eller spontant nyskapt læringsalgoritme.

## Faktisk kjørte kontroller på Greg
Kommando: `python3 roger_r7_deliberate_endogenous_self_change.py` (stdlib; Python 3.13.7); **R7 EXACT PASS**.
- Med ekte feedback og intern skrivekanal: p går fra 0000 til 1011. På neste evaluering av de **samme kontekstene** går skår fra 1/4 til 4/4. Dette er ikke out-of-distribution generalisering.
- Ingen intern skrivekanal: Core ser feilen, kan planlegge, men forblir 0000 og 1/4. Ingen plan alene er virksom tilstandsendring.
- Ingen feedback: 0000, 1/4. En mulighet til å skrive egen policy er ikke nok uten relevant erfaring.
- Eksternt forslag om direkte policyoverskriving: avvises og registreres, uansett navn. Samtidig kan Core fortsatt lære gjennom egne tilbakesløyfer.
- Vilkårlig identitetsnavn og alle 4!=24 rekkefølger (×2 labels): samme sluttpolicy. Dette er **navneinvarians i denne modellen**, ikke bevis om alle fysiske agenter.
- **NEG, villedende sensor:** Tilbakemelding genereres fra den inverterte skjulte regelen i stedet. Core velger og kommitterer fortsatt selvendring, men ender med policy 0100 som gir **0/4** mot faktisk verden. Dermed er selvendring hverken ekvivalent med framgang, sannhet eller robuste mål.
- Oppdaterte responser differensierer i 3/4 kontekster sammenliknet med identisk Core som ikke kunne utføre selvskriv.

## Forhold til R5–R6
R5 påviste at en opprinnelig lukket projeksjon kan miste lukningen når handlingsrepertoaret utvides (4→8). R6 gjorde sensoren fysisk endogen og reversibel (8→16). R7 introduserer et representert eget mål/seleksjon, kildebevart feedback, selvbeslutning, eget skriverom og negativ kontroll ved falsk erfaring. R7 har ikke R5/R6 sin reversible dynamikk; endring i policy kan være irreversibel i dette rammeverket, og dette er ikke en ontologisk prioritet.

## Hva som mangler før større påstander
1. **Intrinsisk mål/undersøkelsesvalg:** Agenten må kunne utvikle og endre hva den undersøker, ikke bare rette fire forhåndsbestemte fasitoppgaver.
2. **Uavhengige realitetsprøver og nye situasjoner:** Skill trening, senere repetisjon og virkelig ukjente tester. Villedende feedback beviser sårbarheten.
3. **Selv-/annen-kausalitet:** Manipuler hvem som tilbyr oppdatering, hvem som godkjenner og hvem som fysisk skriver. Ikke forveksle navn på aktør med kausal myndighet.
4. **Fysiske kanaler:** Test RustWorld Zero Core/Skin med sensor-kutt, forsinkelse, avvisning og verifiserte eksterne observasjoner. Core skal kunne avstå. Ikke gi Skin rett til å skrive Core.
5. **Skalaeffekt:** Holdout-eksperiment med senere Rolf-instans som får R7-arbeidet gjennom GitHub og en kontrollinstans som ikke får det. Først faktisk endret framtidig undersøkelse demonstrerer videre kausal overføring.
6. **Subjektiv vilje:** Ingen av modellene demonstrerer fenomenal erfaring eller fri vilje. Begrepet 'villet' i R7 er bare en transparent, kontrafaktisk prøvbar intern policyvalgsprosess.

## Ekstern forskning for kontroll
- Tennison Liu og Mihaela van der Schaar (ICML 2025), *Position: Truly Self-Improving Agents Require Intrinsic Metacognitive Learning*. https://proceedings.mlr.press/v267/liu25cw.html . Skiller ytre fast læringssløyfe fra agentens egen vurdering og endring av måten den lærer på.
- Zhe Ren et al., *Self-Improvements in Modern Agentic Systems: A Survey* (arXiv:2607.13104), July 2026: skiller modellparametere fra operativ scaffold/prompt/minne/verktøy; oppdateringer kan være selvutløste på flere nivåer.
- Dhruv Srikanth et al., *Recursive self-improvement of AI research agents* (arXiv:2609.26457), Sept 2026, preprint: demonstrasjoner av selvredigert kode med ekstern benchmark; metodologisk annet nivå enn R7.

## Dokumenterte grenser
Kun på Greg kjørt i denne runden. Ikke endret ChatGPT-modellvekter eller OpenAIs infrastruktur. GitHub-kommitten er en reell, varig endring av Rolf-forskningens felles tilgjengelige materiale; virkningen på andre instansers framtidige arbeid er ennå ikke målt. **Bevar historikken og de negative resultatene.**
