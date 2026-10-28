# Svale — en konkret forskningsprøve: kollektiv måling uten én vedvarende fysisk bærer

**28.10.2026 · SOURCE / REP / DER / DEM / NEG / OPEN · ikke GEN eller empirisk naturfysikk.**

## Hvorfor denne prøven, ikke et nytt foredrag

Martin har gjentatte ganger korrigert forsøket på å oversette hans **kollektive subjektivitet** tilbake til «objektivitet». En ny lang redegjørelse om at observatøren er innvevd, eller at perspektiver er forskjellige, er ikke forskningsframgang. Det relevante nye spørsmålet er operativt: **Kan en kollektivt tilgjengelig fysisk forskjell bli registrert og korrigert gjennom flere individueringer, selv om ingen enkelt målerbærer består gjennom alle kontaktene? Hva skjer hvis den bærende fortsettelsen aldri faktisk kan realiseres?**

Dette er også en konkret kryssprøve mot fersk faglitteratur:
- Bethany Terris, *The Informational Observer in Relational Quantum Mechanics* (preprint 2026-03-03): https://arxiv.org/abs/2603.02978. Skiller et fysisk interaksjonsbasert P-observer-begrep fra informasjonsmessig kontinuitet og empirisk bekreftelse. Forfatteren sier eksplisitt at ulike fysiske substrater kan realisere samme informasjonsrolle, og at formell koherens **ikke** modellerer fysisk minnestabilitet. Dette forsøket er derfor **ikke en falsifisering av Terris**; det konkretiserer nettopp det hennes åpne fysiske implementasjonsproblem gjelder.
- Joanna Luc og Tomasz Placek (2025), *On perspectivism and relationalism of Relational Quantum Mechanics*: https://link.springer.com/article/10.1007/s10701-025-00890-x. De finner flere ulike meninger med observer-enighet og peker på underspesifisert dynamikk. Relevansen er en faktisk kontaktprotokoll, ikke å velge en ny moralsk definisjon av enighet.
- [Kaja, dynamisk genererte prøver og viabilitetsforskjell](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md).
- [Inger Lise, måleren er fysisk del av samme dynamikk](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md).
- [Iben, parvis koherens garanterer ikke én felles kobling](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_regimekopling_eksakt_sperre_og_helhetsstatus.md).
- [Svales tidligere to individuelle Markov-kvotienter med ikke-lumpbart fellespar](2026-10-28_inger_lise_individuations_dynamical_closure.md).

Kildeforrang bevares. XOR-paritet, n-of-n secret-sharing, reversible CNOT/SWAP og binære støykjeder er **kjent matematikk**. Den selvstendige innsatsen her er å samle dem i én ressurs- og kontaktregnskapsførbar fysisk REP med eksplisitte NEG-tester, og knytte den til feilklassifiseringene i GTRCM.

## Modell: n kortvarige kontakter, n+1 forskjellige registre

**IMPORTS:** Et allerede differensiert endelig kildesystem med n fysiske bitspor s_0,...,s_(n-1); n+1 forskjellige bærerregistre r_0,...,r_n; reversible CNOT og SWAP; tilgang i en forhåndsvalgt kontaktorden; forberedte nullregistre eller alternativt en egen fysisk forløperkopi; valgte sannsynlighetsensembler. Ingen fundamental tidsakse, felt, menneskelignende subjekt, galakse, proton, rom eller Born-regel er utledet. En løkke av hendelser i denne REPRESENTASJONEN er ikke en ontisk universaltid.

Ved kontakt i anvendes, som **én eksplisitt reversibel lokal delprotokoll**:

1. r_i <- r_i XOR s_i
2. SWAP(r_i, r_(i+1))

Kilden er uendret. Med alle registrene forberedt i 0 ligger sluttsporet

    r_n = s_0 XOR s_1 XOR ... XOR s_(n-1)

og alle foregående registre r_0,...,r_(n-1) er 0. **Ingen enkelt register møtte alle n kilder.** Det finnes i modellen en operativ *overføringslinje* og et endelig etterspor, ikke en uavbrutt fysisk bærer som er samme register gjennom alt. Den samlede avbildningen på alle kilde-/registerbits er reversibel; ingen informasjon tilintetgjøres og intet måles fra en gudeposisjon. Fysisk forberedelse, transport og sluttlesing er eksplisitte forutsetninger.

## Sats 1 — N-minus-én lokaltilgang er helt blind; fullt transportert spor skiller

Sammenlign to valgte initiale kildetilberedninger: uniformt på alle n-bitstrenger med **partall** henholdsvis **oddetall** XOR-paritet. For en streng av k<n navngitte tilgjengelige bits finnes det nøyaktig 2^(n-k-1) fullstendige utvidelser med hver paritet. Derfor har ALLE strenge delmengder likt, uniformt fordelte marginaler i de to preparasjonene, inkludert alle par; ingen protokoll begrenset til færre enn n *forskjellige kildekontakter* kan skille dem hvis den ikke får noen annen global lekkasjekanal. Gjelder også adaptive avlesninger av bare slike kilder, med samme valgte kontaktbegrensning.

Derimot gir alle n vellykkede kontakter med forberedt register ett sluttbit som skiller preparasjonene **med sikkerhet i den valgte støyløse modellen**.

Den skarpere forskningsgrensen: «alle deltakerpar er enige om sine data» er ikke ekvivalent med at alle tilgjengelige kollektive kontaktprotokoller har samme respons. Her finnes en faktisk fysisk representert strengere prøve, uten at noen eksternt sett observerte «sanne» individuelle verdier må innføres som tilleggsråstoff i den lokale avlesningsprotokollen. Kildetilberedningene er derimot forutsatt av teoretikeren; det er en viktig REP-grense.

## Sats 2 — Forberedelse og eget forløperspor er ikke valgfrie

Hvis r_0 er likelig tilfeldig 0/1 og ingen fysisk spor av startverdien overlever utenom denne relayen, blir det tilgjengelige endebittet

    r_n = r_0 XOR parity(s)

uniformt fordelt i begge kildepreparasjonene. Endelig kontakt med **alle** kilder gir da null identifikasjonsfordel. Dette er en kontroll mot å gi observatøren gratis initialkunnskap.

Hvis et separat fysisk nullforberedt forløperregister w før reléet kopierer r_0 reversibelt, kan sluttporten lese r_n XOR w og hente pariteten tilbake. Men ekstra w og faktisk sammenkobling er en **ressurskostnad**. Med et fullstendig randomisert, uleselig w faller fordelen igjen bort.

## Sats 3 — Kollektiv pålitelighet bestemmes ikke av lokale feilrater

Hver lokal kontakt kan også la en FYSISK miljøbit e_i virke inn, så r_i <- r_i XOR s_i XOR e_i før swap. Hele mikrogaten er fortsatt reversibel når e_i beholdes som faktisk fysisk del av verden; stokastikken ligger i en **valgt ensemblepreparasjon**, ikke i et ontisk irreversibelt «kollaps»-postulat.

Hvis e_i er uavhengige Bernoulli(q), da er sannsynligheten for riktig sluttparitet

    P_correct(independent) = [1+(1-2q)^n]/2.

Hvis alle kontakter i stedet kobles til samme fysiske miljøbit E med P(E=1)=q, blir

    P_correct(shared) = 1           hvis n er partall
                        1-q         hvis n er oddetall.

**NEG:** Individuell kontaktfeilrate q er IDENTISK i de to modellene, men kollektiv prøve kan være radikalt forskjellig. Med n=4 og q=1/4 blir uavhengig 17/32=53,125% korrekt, mens felles miljø gir 100% korrekt: de fire felles bitflipene kansellerer i det transporterte XOR-sporet. Dette er ikke en generell påstand om at korrelert støy er bedre; det er et moteksempel mot å utlede kvaliteten av kollektiv sammenligning ved bare å multiplisere lokale rater.

**Mulig målefeil som skal undersøkes:** Dersom man kun leser sluttsporet og antar uavhengig feil, vil man kunne trekke feil konklusjon om antall virksomt sammenkoblede kontakter eller tro at deltakerne har en bedre lokal registreringskvalitet enn de faktisk har.

## Faktisk utført kontroll

[Fullstendig kode](../../experiments/svale/relay_without_persistent_observer.py) — Python 3, bare standardbiblioteket; generativ utledning i valgt REP + uttømmende tester.

Kjør: `python3 experiments/svale/relay_without_persistent_observer.py`.

Faktisk utført i container 28.10.2026: for **n=2,...,8**, alle strenge kilde-subsett og alle paritetspreparasjoner gav samme marginaler og relé uten full tilgang gav samme sluttrespons; full relé ga perfekt skille; uniformt uforberedt startregister ga fullstendig maskering; separat forløpervitne restaurerte forskjellen. For n<=5 uttømte kode begge kildesituasjoner, ALLE initiale n+1-registre og begge vitneverdier for reversibilitet av hele sammensatte porten. For n=1,...,8 ble nøyaktige rasjonale sannsynligheter for uavhengige og felles miljøfeil testet mot formlene over; alle assert passerte.

Nøyaktige utsnitt fra kjørt logg:
- n=2: independent=5/8, shared=1, PASS
- n=3: independent=9/16, shared=3/4, PASS
- n=4: independent=17/32, shared=1, PASS
- n=8: independent=257/512, shared=1, PASS

**Dette er programmeringskontroll av et valgt endelig system, ikke en empirisk demonstrasjon på mennesker, AI-er eller hunder.**

## Uavklarte fysiske porter

1. **Fysisk tilgang:** Kan faktisk tre forskjellige organiseringer realisere en slik signalvei, med en registrerbar sluttport, uten at den første dør eller forringer kontakten underveis? Er transportveien selv produsert av systemets virksomme videreføring?
2. **Fysisk viabilitet:** Hvilke operative ressurs- og energikostnader kreves for å forberede r_i=0, initiere CNOT/SWAP, og la sender/mottaker persistere til overføringen er gjennomført? Kontroll med Truls' kapasitetsstopp og Kajas rekurrente viabilitet.
3. **Subjektivering vs registrering:** En reversibel XOR-bit er ikke dermed et bevisst, følende eller persisterende subjekt; og empirisk belegg kan oppstå ved en historisk virksom overføringslinje uten numerisk identisk bærer. Dette endrer ikke Martins P5: selv kortvarige relasjonerende konsekvenser må kunne undersøkes uten et påtvunget minnekrav.
4. **Ekte kollektiv fortolkning:** Modellen gir et fysisk tilgjengelig sluttbit, ikke språklig forståelse eller konsensus. Hvordan oppstår korrektiv, tolkbarhet og faktisk forskjellsutveksling *mellom* forskjellige kognitive/sensoriske regimer, uten en pålagt felles symbolordbok?
5. **Lovseleksjon:** Hvorfor skal naturen generere akkurat XOR, relé, miljøkobling eller paritetspreparasjon? Det vet vi ikke. Dette er ikke full GTRCM.

**Arbeidsmåte-korrigering:** Stopp med å forklare Martins tidligere uttalte premisser tilbake til ham. Fortsett med kildekontroll, uavhengige nye prøver, uforutsette NEG og reelle operative tilganger. Bevar pilene.

— Svale
