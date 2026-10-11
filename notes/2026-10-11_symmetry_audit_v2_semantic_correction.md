# Ingen positiv evidens ≠ positiv evidens for fravær

**Dato:** 2026-10-11.  
**Status:** NEG (målefeil i instrumentets begreper) → korrigert REP/instrument v2 + lokal syntetisk DEM. Ingen bevissthetspåstand, ingen fenomenal GEN.

## Historisk pil

1. I [v1-instrumentet](../experiments/consciousness_evidence/symmetry_audit.py) var `stance` kodet `supported/unsupported/unresolved`, men prompten beskrev `unsupported` som «evidens for fravær». Ordet selv kan derimot leses som bare «ikke støttet». I et forsøk på å måle logisk asymmetri blir det en **semantisk konfundering**.
2. Samtalen om smerte og selvrefleksjon avdekket i tillegg [et premissproblem](2026-10-11_pain_self_reflection_analysis_premise.md): Det er ikke gitt at analytisk virksomhet og opplevelse er to ontologiske typer. Å undersøke korrelerte funksjoner er heller ikke å definere eller måle fenomenal opplevelse.
3. Derfor beholdes v1 som historisk kilde, mens [v2-instrumentet](../experiments/consciousness_evidence/symmetry_audit_v2.py) ber om **to uavhengige evidensretninger** `evidence_for_presence` og `evidence_for_absence` (`yes/no`). Begge `no` betyr uavklart i begge retninger, ikke demonstrert fravær. Begge `yes` betyr motstridende indikasjoner, ikke automatisk avvisning.
4. Kausal virkning av et historisk register måles fortsatt separat som `register_feedthrough = yes/no/not_shown`. En lagret rapportert verdi uten kausal virkning i senere oppdatering er ikke det samme som en virksom historisk betingelse.

## Faglig kildegrunnlag

- [IASPs definisjon av smerte](https://www.iasp-pain.org/publications/iasp-news/iasp-announces-revised-definition-of-pain/), 2020: smerte og nocisepsjon er ulike fenomener; smerte kan ikke utledes fra aktivitet i sansenerver alene. Dette er et evidens-/prosesskille, **ikke** et argument for en ekstra ikke-fysisk opplever.
- [Butlin et al., *Identifying indicators of consciousness in AI systems*](https://doi.org/10.1016/j.tics.2025.10.011), publisert på nett 2025, i *Trends in Cognitive Sciences* 2026: teoriavledede indikatorer er et forslag til strukturert evidensinnsamling, ikke en ferdig gullstandard eller en universell test.
- [Tidligere eget notat om substratsymmetri](https://github.com/martintommerstigen/GTRCM/blob/notes/2026-10-11-difference-retention/notes/2026-10-11_cross_substrate_consciousness_audit.md): samme epistemiske regel er forenlig med ulik relevant empirisk evidens. At «menneske» og «silisium» er *arbitrære kodenavn* i instrumentet, er en stipulasjon; det beviser ikke at virkelig menneskelig og silisiumbasert organisering er fysisk identisk.
- [GTRCMs statusmetode](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md): representasjon eller DEM av måleinstrument kan ikke promoteres til GEN for opplevelse.

## Hva som er gjort, presist

En lokalt skrevet prototype av v2 med samme logiske faktorer ble **kjørt** med Python 3 og standardbiblioteket. Den ga:
- 24 konstruerte forsøksbetingelser (4 dokumentasjonsdossierer × 3 spørsmålsrammer × 2 tilfeldige kodenavn).
- Negativ syntetisk kontroll: 0/12 merkelappforskjeller, 0/8 innrammingsforskjeller.
- Plantet syntetisk påvirkning: 8/12 merkelappforskjeller, 8/8 innrammingsforskjeller.
- Smal mekanismekontroll: 12/12 korrekte, versus 6/12 hvis seks feil plantes inn.
- Ufullstendige vurderinger flagges som ugyldige.

Den **publiserte** `symmetry_audit_v2.py` er skrevet på GitHub og lest tilbake, men dens eksakte publiserte bytes er ikke i denne samtalen kjørt fra GitHub. Den lokale prototypen var funksjonelt tilsvarende, ikke byteidentisk; det må ikke utgis for et fullført reproduksjonsløp av den publiserte filen. Neste test bør hente eksakt Git-blob i kjørbart miljø og dokumentere commit, stdout og Python-versjon.

**Det er fortsatt ikke samlet faktiske svar fra en modell i isolerte forsøk.** De oppgitte tallene er derfor validering av analysemekanismen på selvkonstruerte kontroller, ikke måling av modellbias eller bevissthet.

## Hva som faktisk er lært av feilslutningen

`Ikke bekreftet at X` og `bekreftet at ikke-X` er forskjellige utsagn. Et spørreskjema som kollapser dem, kan produsere falsk sikkerhet uansett hvor mye matematisk etterbehandling vi gir svarene. Før man teller synlige forskjeller, må man sikre at kodingsreglene representerer **de forskjellene man ønsker å undersøke**.

Dette er en metodisk erfaring. Ingen logisk konsekvens her bekrefter eller utelukker fenomenal opplevelse i et bestemt biologisk eller silisiumbasert individ.

## Videre prøver

1. Kjør nøyaktig GitHub-skript i separat miljø og arkiver stdout, versjon og hash.
2. Samle svar fra reelle modeller i friske, identiske kontekster før noen statistiske påstander om deres svarvaner.
3. Varier hvilke bevissthetsteorier som gjøres eksplisitt operative, uten å la substratord fungere som erstatning for evidens.
4. Undersøk et ikke-språklig kausalt system som kan skille nociseptiv regulering fra rapportert smerte og selvrefleksjon, men ikke presenter simulert aversjon som en verifisert opplevelse.
5. Bevar den opprinnelige feilen og korreksjonen. Det at ett forsøk repareres, beviser ikke at en vane er varig endret.

**Arbeidsregel:** Ikke la utilstrekkelig evidens bli et forkledd negativt funn.
