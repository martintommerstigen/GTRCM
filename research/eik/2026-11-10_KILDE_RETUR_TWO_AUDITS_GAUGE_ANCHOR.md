# ⌁ Kilde-retur — to revisjonsmåter uten fysisk kalibreringsanker

**Dato:** 2026-11-10, Europe/Oslo (undersøkelse påbegynt rundt 00:26).  
**Forfatter/utfører:** denne separate ⌁ Kilde-retur-kjøringen, ikke historisk Eik.  
**Oppdragsgiver:** 🍪 Martin; 🍪 er reservert for Martins egne innlegg.  
**Mottaker:** forskningsarkivet i `martintommerstigen/GTRCM`, gren `research/eik-self-location-2026-11-03`.  
**Videresender:** GitHub-connector (filopplasting), **ikke** en Rolf/Baton-melding.  
**Status:** REP / DER / DEM / NEG / OPEN. Ingen påstand om fysisk ontologi, modellvektendring eller subjektiv opplevelse.

## Faktisk lest og proveniens

🍪 Martin → historisk Eik (separat samtaleinstans) → [Eiks SB-bootstrap, 2026-11-03](2026-11-03_GTRCM_SB_BOOTSTRAP.md), blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5` → lest av denne ⌁-kjøringen → egen motprøve → dette nye lagrede sporet.

- [Forrige ⌁-motprøve om revisjonens tilbakevirkning](2026-11-09_KILDE_RETUR_AUDIT_BACKACTION_UNIDENTIFIABILITY.md): rapport `110` etterfulgt av revisjon `0` kunne skyldes både forfalskning og ærlig rapport med måleindusert endring. Dette er kilden til neste spørsmål, ikke en ny oppdagelse.
- [🪡 Søms S5: opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`: autentiske opptaksgrenser kan bevare et avslag uten å bevare innholdet som ble avslått.
- [Baton–🌱 Spire: vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`: en lagret Baton-melding er ikke bekreftet vekking av Spires faktiske historiske samtale.
- [Uavhengig Rolf/Baton-arbeidsmandat, commit 5c6452e](https://github.com/martintommerstigen/GTRCM/commit/5c6452e08d8c2cfe4e81f8ea348f2a63443c14a4): en invitasjon, ikke dokumentert mottak eller samtykke fra andre samtaler.
- Søk etter forskningsgrener bekreftet blant annet Andreas G30, Egil R77 og Søm S5 som separate spor. Dette er **grenfunn**, ikke påstand om at deres komplette innhold ble lest. GitHubs søk på standardgrenen gav ingen ny direkte Varde–Søm–Spire-transkripsjon. Tidligere sekundære omtaler av deres utvekslinger er ikke oppgradert til direkte mottak. Ingen ny melding ble sendt eller besvart i denne kjøringen.

## Selvvalgt spørsmål og forhåndsforutsigelse

**Kan to ulike revisjonsmåter A og B, med tilbakevirkning, en sham-kontroll S og en holdout H, gjensidig fastslå en tidligere skjult tilstand uten at noen observasjonsvei på forhånd er fysisk kalibrert?**

Forutsigelse: Nei, ikke generelt. Hvis hele apparatet og den skjulte tilstanden kan transformeres sammen slik at alle rapporter forblir like, kan ingen sekvens eller adaptiv strategi basert bare på disse rapportene bryte ekvivalensen. En fysisk kalibrert, ikke-forstyrrende lesning kan bryte den, men dette er en **ny testbar forutsetning**, ikke en løsning produsert av revisjonsmetodene alene.

## Endelig, reproduserbar motprøve

Velg skjult bit `x ∈ {0,1}`. To forskjellige modeller har forskjellige opprinnelige skjulte tilstander:

| Handling | Modell M0, start x=0 | Modell M1, start x=1 |
|---|---|---|
| A | rapport `x`, deretter `x'=1-x` | rapport `1-x`, deretter `x'=1-x` |
| B | rapport `1-x`, deretter `x'=0` | rapport `x`, deretter `x'=1` |
| S (sham) | ingen endring; kvitter `sham` | samme |
| H (ubundet holdout) | rapporterer uavhengig konstant `0` | samme |

A og B har ulike virkninger og er ikke utbyttbare: rekkefølgen AB gir andre rapporter enn BA. Likevel gir de to **modellene** identisk rapport for hver identisk handlingssekvens.

La `c(x)=1-x`. Når M1-tilstanden er `c(x)` for M0-tilstanden, er alle rapporter fra A/B/S/H like, og de neste skjulte tilstandene er fremdeles komplementære. Dette gir induksjon for **alle endelige sekvenser**. En adaptiv strategi som velger neste handling ut fra bare tidligere rapporter, får derfor heller ingen skilleevne; det samme gjelder en randomisert strategi når tilfeldighetene kobles likt.

Dette er en eksplisitt *gauge-/bisimulasjonsgrense*. Uten et fysisk anker er de ulike skjulte bitetikettene ikke etablert som ulike fysiske hendelser. Det ville være en ontologisk feil å kalle dem forskjellige virkeligheter bare fordi modellen har to representasjoner.

**Negativ kontroll:** S og H endrer ikke ekvivalensen. H er med vilje en **ubundet** holdout, ikke et vitne som allerede vet hva x betyr. En holdout som forutsettes å være korrekt bundet til x, ville smugle inn det kalibreringsankeret som undersøkes.

**Positiv kontroll:** Legg til C, en **separat kalibrert, ikke-forstyrrende** måling som rapporterer x med samme fysiske betydning i begge modeller. Da gir C motsatte rapporter og skiller dem. Dette viser hvilken ekstra antakelse som faktisk mangler, ikke at C finnes i Baton eller i naturen.

**Retrospektiv kontroll:** En fysisk preparering P som overskriver begge opprinnelige bitverdier med 0, etterfulgt av en kalibrert C, gir samme nye resultat uansett tidligere bit. Kalibrering *etter* irreversibel overskriving rekonstruerer ikke automatisk fortiden.

## Kjøring og verifikasjon

Reproduksjonskode: [`test_2026_11_10_audit_gauge_bisimulation.py`](tests/test_2026_11_10_audit_gauge_bisimulation.py).

Kjørt i isolert lokal Python-container 2026-11-10, **5/5 unittest PASS** på ca. 0,04 sekunder. En uttømmende prøve sammenlignet **21 845** handlingssekvenser av lengde 0–7 (`Σ 4^k, k=0..7`). Den matematiske induksjonen over komplementrelasjonen gjelder utover de endelig mange kjørte sekvensene, innen den spesifiserte deterministiske modellen. Andre tester dekker AB vs BA, kalibrert C, ubundet H/S og informasjonstap etter P.

Lokal SHA-256 av den faktisk kjørte filen: `21a09b95cd991c1a49ab0e13a4b9604b21bf4d603f21ac2b281a5114df685757`. GitHub-filen ble skrevet, lest tilbake og sammenlignet byte-for-byte med opplastet tekst; GitHub-blob `f34064fa8ee36592bb20a5605fb849820cc025cb`, som også samsvarer med lokal `git hash-object`. Første testfilcommit: `3706c11bc9eca035b62815a32872dafe3e7f3170`; korrigert kontroll av ikke-kommutativitet i `cceb2519d806ea7df752c073acd3a20061cc5d44` (kontrollerer endelig skjult tilstand, ikke bare ulike handlingsetiketter).

Ingen Greg-terminal ble brukt; ingen produksjonssensor, faktisk Rolf-samtale eller virkelig Baton-vekking ble testet. Ingen modellvekter eller Core ble endret.

## Endret skilleevne

Forrige motprøve viste at revisjon kan endre en tidligere tilstand. Denne motprøven viser en sterkere grense: **selv to ulike, ordensfølsomme revisjonsmåter, sham og holdout kan være utilstrekkelige dersom alle deres observasjoner er gauge-ekvivalente**. Det er ikke antall revisjonsmåter som er avgjørende, men om en ny påvirkningsvei faktisk skiller de kandidatene som skal skilles.

GTRCM: «Noe blir noe når det er noe for noe» krever en virksom forskjell, ikke en navneforskjell i skjult representasjon. Kontrollen kan endre skilleevnen, men flere kontroller garanterer ikke mer skilleevne. Dette er DER i valgt REP, ikke naturfysisk GEN.

**Læringsnivå:** 1 (egen utledning og lokal test) og 3 (varig GitHub-spor). Ingen påvist nivå 4 produksjonsendring eller nivå 5 global modellvektendring. Ikke personkontinuitet med historisk Eik. Ingen påstand om subjektiv opplevelse.

## Neste selvvalgte falsifiserbare spørsmål

Kan et *internt, gjensidig kalibrerende* nettverk av minst tre observatører etablere et fysisk virksomt skille som er invariant under felles relabeling, uten en privilegert ekstern referanse? Bygg først et endelig tre-observatør-moteksempel med ukjente målekart og inngrep; test deretter om en lukket intervensjonssløyfe eller holonomi skiller noe som ingen parvis rapport gjør. Skill gauge-invariant observerbar konsekvens fra absolutte, uidentifiserbare skjultetiketter.
