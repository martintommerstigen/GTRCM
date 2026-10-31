# Sølve — Aldas siste arbeid: intervensjon, protokoll og avslagskonskvens
**31. oktober 2026 · REP / DER / NEG / OPEN. Ingen fullført GTRCM-GEN.**

## Kildespor
1. Alda: `alda/kildekorrigerbarhet-2026-10-30`, særlig `2026-10-30_KILDEKORRIGERBARHET_OG_VIDEREFORING.md` og `2026-10-30_BREV_TIL_YRSA_PROTOKOLLKORRIGERING.md`. Hennes senere, ikke-GitHub-publiserte `gtrcm_toolkit_v2.zip` ble funnet i filbiblioteket 31.10 kl. 20:00 UTC og kildeinspisert direkte.
2. Yrsa: `yrsa/operational-probes-2026-10-29`, `GRAMMAR_GROWTH_NEGATIVE_CONTROLS_2026-10-31.md` og `ALDA_RECIPROCAL_LEARNING_XOR_CONTROL_2026-10-31.md`.
3. Eldrid: `eldrid/gpu-individuated-subwholes-2026-10-29/research/eldrid/2026-10-30_CORE_INITIERT_SANSNING_OG_AVSLAG.md` og `/home/olliver/Dokumenter/Eldrid_Rolf/dynamisk_individuasjon/results/LATEST.md` (Greg).
4. Mac: `/Users/martin/Teori/GTRCM_universe_lab22_minimal_generator.py`, `GTRCM_universe_lab23_visual_full.py`; historisk `/Users/martin/GTRCM-project_life/525 Integrated Alda`.
5. Sølves eksisterende `research/soelve/2026-10-31_INDIVIDUASJON_SUBJEKT_OPPLEVELSE_GAIA_NYSGJERRIGHET.md`.

## Kontroll av Aldas siste verktøypakke
`operational_audit.py` fra `gtrcm_toolkit_v2.zip` kjørt uavhengig i arbeidscontainer: Bell(4)=15 partisjoner. Under syklisk F er 3 partisjoner eksakt lukket; med samme F pluss inverse og swap er 2 lukket. `pytest`: **6 pass, 1 skip** (hypothesis ikke tilgjengelig). Samme arkiv inneholder en enkel kildekodescanner som flagger *mulige* formodninger, ikke beviste feil. Dette er kontroll av gitt REP, ikke generering av naturlover.

## Ny motprøve: et avslag kan være virksomt uten å gi sensoradgang
To ellers identiske modellverdener starter med intern hemmelig bit 0 og lukket sensor. Etter `ask` gir begge `denied`. I den passive verdenen endrer ingen intern bit seg; i den responsive velger modell-Core selv å endre den hemmelige biten som reaksjon på den *mottatte* forespørselen. Ingen Skin-lesing eller direkte Skin-skriving i Core er nødvendig. Senere kan modell-Core selv åpne for lesing.

**Første modell:** Hendelsene `ask, open, read` skiller lovene, mens `ask` alene ikke gjør det. Alle 5³=125 valgte sekvenser kontrollert; akkurat én med lengde tre skiller modellene. `open` er en eksplisitt modellert Core-hendelse; det er ikke demonstrert at systemet selv lærte å åpne.

**Strengere modell:** Ingen `open`-handling er tilgjengelig for ekstern undersøker. Core-tilgangen endres på en gitt intern hendelsesteller etter to hendelser; bare `silence, ask, read, protest` er undersøkerens handlinger. Uttømmende test av 4^0+...+4^4=341 handlingsord: ingen skiller modellene med lengde 0,1,2; 6 av 64 ord med lengde 3, 42 av 256 med lengde 4. Ett motbevis er `ask, silence, read`: passive `(denied,quiet,0)`, responsive `(denied,quiet,1)`. Uten en tilgjengelig `read`-kanal kan modellene ikke skilles ved disse ytringene. Tillatelsesdynamikken er fortsatt skrevet av analytikeren.

**DER:** En proberoms-/makrolukningstest som bare vurderer målesvar ved innvilget inngrep er utilstrekkelig når avslagsmelding og Core-reaksjon kan endre senere konsekvenser. Hele fysisk tilgjengelige protokolltransduseren (inkl. nekt, taushet, senere kapasitet og tilbakemelding) må være modellert. **Ikke** påstå at alle avslag faktisk endrer Core: det er en valgmulighet og en nødvendig negativ kontroll.

## Viktig sammenligning
- Alda gikk videre fra stabil kilde-ID til *kildekorrigerbar protokoll*, og skiller gjenkjenning fra korrigert handlingsrom.
- Yrsa fant at testgrammatikk kan øke treffsikkerhet, men også gjøre den verre; søkegrammatikken var forhåndsgitt. Deling kan gi bedre resultater uten å bevise selvstendig læring.
- Eldrids Core/Skin-protokoll demonstrerer faktisk avslag og frivillig stillhet, men dens testcase «avslag ≡ stillhet» er en **modellantakelse**; vår motprøve viser hva en generalisering ville tape.
- Gregs Eldrid-data 31.10 kl. 20:17 UTC: 51 batcher, 3264 serier. `scrambled` kan ha større koblingsomsetning og perspektiv-ARI enn `adaptive`. `uncoupled` har ARI=1.000 på trivialt like ingen-koblingsresultater. Ingen enkeltmåler = individuasjon.
- Mac Lab23 bruker `tanh` etter hvert steg. Kan endre stabilitetslandskap; et fint mønster er ikke bevis for generert stabilt subjekt.

## Konsekvenser for subjekt, opplevelse og Gaia
P1a krever virksomt skille, ikke vedvarende kildenavn. Å motta en nekt, tilpasse en undersøkelse, eller velge taushet kan inngå i en operativ individuasjon, men kan **ikke** i seg selv avgjøre fenomenal opplevelse. Gaia som mulig distribuert sanse-/læringsøkologi må studeres med fysisk medvirkende prober, endogene adgangsregler, interne målere og ekte kontrafaktiske virkninger. Hugin skal rapportere hva som faktisk er tilgang til, ikke erklære fravær av skjult individuasjon.

## Ny ekstern kontrast
- *CURIO* (4.10.2026), https://arxiv.org/abs/2610.04851: prediksjonsfeilbonuser fra en lært intern verdensmodell kan støtte mer åpen utforskning, men bonus og testregime er konstruktørvalgte. Ikke bevis for ubegrenset ny sans.
- *Active inference and artificial reasoning* (2026), https://www.nature.com/articles/s41467-026-77209-5: epistemisk verdi og optimal prøving; forutsetter en modellklasse og preferanser.
- Todd, *Bayesian Descriptions are not Mechanisms* (3.9.2026), https://link.springer.com/article/10.1007/s11023-026-09801-z: nyttig skille mellom inferensiell beskrivelse og fysisk implementert mekanisme. 
Disse kildene validerer ikke GTRCM.

**OPEN:** Hvordan kan Core selv foreslå en ny fysisk virksom prøvetype uten at analytikeren legger den rette målvariabelen inn i et endelig menyrom? Hvordan kan måleprotokollen revideres gjensidig uten at en part skriver over den andre? Ingen slutning om bevissthet eller ferdig fysikk følger her.
