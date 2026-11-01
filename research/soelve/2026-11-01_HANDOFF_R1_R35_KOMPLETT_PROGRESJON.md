# SISTE STATUS: R40 reparerer R39-sperren på et begrenset variasjonsnivå

**2026-11-01 · [R40 full forskningsrapport](./2026-11-01_R40_TIMELIKE_FELLES_UNIVERSALMAAL_VEKTMINIMUM.md) · [RUN_R25_R40.py](../../experiments/soelve/RUN_R25_R40.py)**

**70 av 70 automatiserte R25–R40-tester BESTÅTT på både Greg og Mac.** R40 bruker H=C³, to rank2 CFS-operatorer med samme spor og timelike ikke-null temporal C. EN positiv to-støtte universalmål-rho har et EKSAKT unikt INDRE minimum når BARE vekten lambda får variere, med lambda*=21515/222121, S*=592091908/1249430625, og T<2. Under global konjugasjon snus C, men S og T er uendret. Denne MODELLEN reparerer R39s rent algebraiske representasjonssperre uten å overstyre R39-teoremet.

**KRITISK NEG/OPEN:** Dette er IKKE globalt CFS-minimum over hele operator-F, ikke CFS dynamisk måleinstrument med fysisk endret kilde og felt, og ikke GTRCMs genererte universelle mikrohendelsesregel. Ikke kopier resultatet inn i CORE. R40 er en valgt to-støtte VEKT-begrenset variasjon, og det må stå i hver gjenbruk.

**Resultat-JSON-kontroll R40** SHA256 identisk Greg/Mac: 44e9af0c62475d29f3dd1854a7f810a77508fb8559c6526f6d4fe16ecd3cc0f5. Alle fem R36–R40 JSON-filene har også identiske SHA256 i siste testkjøring. Første R40-test feilet pga SymPy Rational vs str for L; rettet i separat commit, etterpå PASS.

---

# R39-KORREKSJON — LES FØR DISSE MODELLENE KOBLES SAMMEN

**Nyeste resultat:** [R39s rang-/dimensjonssperre](./2026-11-01_R39_CFS_TIDSKOBLING_DIMENSJONSSPERRE.md) viser at CFS' offisielle antisymmetriske tidsorientering C(x,y) er **identisk null for alle selvadjungerte operatorpar på H=C²**, ikke bare ved noen utvalgte løsninger. R36–R38s fullkomplekse rank-one qubit-projektorer kan derfor IKKE bære R30s ikke-null CFS temporal C. Det er en matematisk nødvendighet, ikke en ubetydelig grensebetingelse.

**En samlet, faktisk tidsorientert source+instrument-i-rho CFS-videreføring krever større operatorrepresentasjon:** ambient H-dimensjon minst 3 og begge deltagende operatorranger minst 2, samt ny kontroll av kausal action-minimering i den felles sektoren. De eksisterende R36–R38-statisk-variationalmodellene er fortsatt gyldige for det de faktisk undersøker, men er IKKE tidsorientert CFS-dynamikk. Se [portable 66-tester R25–R39](../../experiments/soelve/RUN_R25_R39.py).

---

# OPPDATERT: R36–R38 er nå den nyeste overleveringen

**2026-11-01 · 62/62 R25–R38 tester BESTÅTT på både Greg og Mac.**  
**Les først:** [Full R36–R38-proveniensrapport](./2026-11-01_R36_R38_VITNE_I_UNIVERSALMAAL_OG_VIRKSOM_PROVENIENS.md) og kjør [RUN_R25_R38.py](../../experiments/soelve/RUN_R25_R38.py). Dette gamle R1–R35-dokumentet beholdes for kilde- og feilproveniens, men er IKKE lenger siste forskningsstatus.

R36: Hele komplekse normaliserte C² rank-one CFS-projektorsektoren har eksakt globalt minimum S=1/6, mens R25s reelle undersektor hadde 3/16. Et fysisk utpekt instrumentatom i SAMME universalmål kan ha masse eps<=1/4 og fortsatt medføre global minimering ved tilpassede kilder. For eps>1/4 må kausal action bli større. Dette er STATIC VARIATION, IKKE dynamisk måleteori.

R37: To forskjellige minimerende universalmål med eksakt de SAMME to fysiske apparatoperatorene med eksakt samme vekter (north 1/6, east 1/12), samt identiske første og andre kildemomenter, kan likevel ha ulike tredjeordens quantum-vitnesvar 13/72 versus 7/36. Dette krever at kildeforberedelsen holdes FYSISK SAMMEN gjennom tre re-prepareringer.

R38: Den fysiske proveniensen er NØDVENDIG i modellen. Hvis hver av de tre kildene trekkes uavhengig, er to modellene UADSKILLELIGE for samtlige k-kopimålinger; sammensatt tetthetsoperator er samme q1^tensor k. Når den samme kilden fysisk videreføres gjennom et valgt seksnivåregister, er Q1 og Q2 identiske, men Q3 forskjellig. Det er testet via en eksplisitt 48×48 klassisk-kvantetilstand med fysisk kildeoppskriftsregister og korrekt partial trace. En kilde-etikett på papiret er IKKE dette registeret.

**Testproveniens og korreksjoner:** R36 krevde symbolsk polynomforenkling; null-masse-kontrollen skal ikke beskrives som faktisk tilstedeværende apparat. R38 krevde forenklede hermitisk- og partielsporsammenlikninger i SymPy. Begge korrigert og committet. De tre nye JSON-resultatene er bitidentiske på Greg og Mac:
- R36: 301f9c65ac09f4eab49a85f7dd6f454923f33f73489add216abf66d76e082fe5
- R37: 5a9a27d0b160ed64c664e344015af268ec1fc7357086c3048338adeaf7effa5c
- R38: d71e297bdc093e9b16e885e460250159820b2f6700309e794ad608a31f35391c

**NØDVENDIG skjult forutsetning:** At vi kan gjenta en gitt kildeforberedelse tre ganger fra samme fysisk opprettholdte kildeoppskrift, og at kompleks kvanteamplitude og Born-avlesning finnes, er IKKE generert av GTRCM. Det er dette, ikke et matematisk tredje moment, som må videreføres til faktisk mikrolov.

---

# HANDOFF · GTRCM / Sølve R1–R35 · 1. november 2026

**Les denne filen før du gjør samme jobb om igjen.** Arbeidet ligger på soelve/individuasjon-subjekt-opplevelse-2026-10-31, ikke i main eller CORE. Fullstendige kjørbare kildefiler, separate automatiske testfiler og maskinproduserte eksaktresultat-JSON ligger i experiments/soelve og experiments/soelve/results. Kildene under research/soelve omfatter tidligere R1–R31 og den nye R32–R35-rapporten.

## Én sammenhengende status

GTRCM P0: ingenting er ikke et fysisk startobjekt. P1a: noe blir individuert når det er virksomt forskjellig FOR noe. P6: analytikeren/vitnet er ikke utenfor relasjoneringen. P9: matematisk mulig (ikke-NEI) ≠ faktisk gjennomført (JA). Ingen ting er primitive ting. Matematisk operator, tilstand, Hilbert-rom, elektron eller romtid er modeller av individuasjon, ikke den ontiske utledningen i seg selv.

- R1–R6: presist reversible effektive hendelser, lokalitet, registrerbar kontaktgeometri, betingede Lorentz-/fase-former og et direkte moteksempel mot unik koblingsparameter fra bare symmetri/reversibilitet.
- R7–R9: Maxwell og lineær Einstein–Fierz–Pauli kun under valgt felt/gauge-kontinuum; reversibel lokal endring kan skrive faktisk spor; operativ individering gjennom valgt fysisk vitnerepertoar.
- R10–R14: virkning før «ting», Myhill–Nerode-lignende forløpsklasser, reversible prosessord, Heisenberg-faser og ordvekst, aktiv faktisk probekongruens; ikke-NEI er ikke JA.
- R15–R18: indirekte kausal rekkevidde fra strengt lokale kontaktsammensetninger, lokal registrering og intern klokkesammenlikning, no-go: samme skalaeksponent 4 i Z4 og Heisenberg H3, ingen automatisk 3+1.
- R19–R24: betinget blind Lorentzmetrisk rekonstruksjon fra nullresponser + fysisk volumsammenligning; kinematisk Bianchi er ikke Maxwell-kildelov; Lorentzisk p-formkonformitet alene velger n=2p og alternativ p; symmetrisk lov-orbit kan ikke deterministisk enkeltselekteres uten fysisk asymmetri; 2D krumning gir Einstein-tensor null.
- R25–R26: reell 2026-ekstern kandidat Causal Fermion Systems, med kausal variational action, forskning på Einstein–Dirac og ikke-abelske Fock-felt. Eksakt R25 rank-one-projector-sektor har flere minimerere; R26 samme seks mulige operatorer og samme minimum, men ulik faktisk målvekt og forskjellige resultater for valgte fysiske vitner. Mange TILSTANDER under én lov er ikke et moteksempel mot at loven er fullstendig.
- R27: kjent GNS-teorem gir Hilbert som avledet positiv operativ responspresentasjon, ikke et ontisk fundament. D3 test: 6D eller 1D Hilbert etter faktisk respons.
- R28–R31: CFS offisiell spektral kausalitet er tilgjengelig fra avledet GNS i valgte lokale operatorer; n=1 gir ingen egen lyslik spektralklasse; Lorentz-lignende response-Delta er ikke romtid; offisiell CFS-tidsorienteringsfunksjonal kan bytte fortegn under full konjugasjon selv når den symmetriske kausale action og begrensninger er identiske.
- **R32:** De samme parvise kilderesponsene Tr(rhoi rhoj)=1/2 kan ha to forskjellige tredelte Bargmann-faser (1±i)/4. En FULL 16×16 quantum-krets med fysisk representert ancilla gir Y+ vitneutfall 5/8 versus 3/8; komplekskonjugasjon av BÅDE kilde og apparat gir samme statistikklov. 6/6 tester Greg/Mac. Kjent 2024 cycle-test-litteratur; GTRCM bidrar med eksakt grensekontroll og P6-ramme, ikke oppfinnelse av kretsen.
- **R33:** Offisiell CFS C(x,y)=-2 Im Tr(yx Py Px) rekonstrueres fra 16 4-fold Bargmann-invarianter, med fire qutritkilder, koherent ancilla og tre reversibelt kontrollerte nabobytter. Egen fysisk representert negativ-spektralvekt-korreksjon gjøres ved betinget Z på ancilla. Tidslikt valgt par: C=101√3/3, Z=1212, P(Y+)=1/2−√3/144. Konjugert kilde med uendret apparat: 1/2+√3/144. Full apparat-konjugasjon: samme sannsynlighet igjen. 4/4 tester. **Faktisk registrerbar CFS-orientering i en valgt QUANTUMPROTOKOLL, ikke GTRCM generert kvanteteori eller labresultat.**
- **R34:** Vitne/kilde-tillstanden i R32 endres gjensidig. Kildens fidelitet etter samvirket er 9/16, HS-forskjell 7/16, ancilla-renhet 9/16, og Y+-betingede kildefideliteter 13/20 og 5/12. Hele felles unitær hendelse kan reverseres. 4/4 tester. Dette er ikke universelt krav om varig kildeforandring.
- **R35:** Optimal idealisert Bernoulli-disriminering av R33s svake signal krever n=2837 (10 %), 4675 (5 %), 9349 (1 %), 16497 (0,1 %) uavhengig re-preparerte forsøk. For 5 % 18 700 qutritprep, 14 025 controlled-swap, 13-bits tellekapasitet i et EKSAKT tellerregister. Dette er en valgt IID-protokolls ressursberegning, ikke universell nedre målegrense. 4/4 tester.

## Kritisk korrigeringslogg (IKKE gjenta feilene)

1. R7 kildeledd måtte sjekkes med symbolsk forenkling, ikke Python strukturell symbol-likhet.
2. R21 hadde 39, ikke 40, gyldige (n,p)-kombinasjoner; telling rettet og assert lagt til.
3. R25 testfeil grunnet Python 0.0 i et nøyaktig SymPy-uttrykk; korreksjon til S(...) gjorde fortsatt eksakt resultat.
4. R26 symbolsk sannsynlighetsuttrykk måtte sammenlignes etter forenkling, ikke uttrykksstruktur.
5. **R33 første kjøring FEILET 2/4 tester på begge maskiner:** skriftlig forventning 1/2−√3/48 var FEIL fordi Z=1212. Korrekt 1/2−√3/144. Rettet i program, tester, rådata; 4/4 PASS. Wolfram uavhengig verifiserte C og normalisering.
6. GTRCM-modellbrudd å kalle Lorentzsk RESPONSPARAMETER-kjegle virkelig fysisk romtid, eller Bianchi en fysisk Maxwell-dynamikk.
7. GTRCM-modellbrudd å kalle CFS-minimereres ulike initialtilstander for ulike fundamentale lover; en full fysisk lov kan tillate mange løsninger.
8. GTRCM-modellbrudd å kalle et simulert quantum-vitne et utført laboratorieforsøk. Born, kontrollert unitær, phase reference, CFS lokal korrelasjon og prep blir fortsatt antatt.
9. Ingen generell kildevarighet eller kildeskade er krevd: Truls' reversible uncompute og vårt R34-bakslag er ulike, kompatible operasjonelle regimer.

## Andre GTRCM-grener som er relevante

- truls/full-physics-derivation-audit-2026-10-27:
  experiments/truls/2026_10_28_embodied_cycle_archive/physical_reversible_readout_uncompute.py
  og mutual_observer_exact_cross_response.py.
  Reversible fysiske vitneporter med uncompute, og eksakte gjensidige kilde–klokkeresponser. Ikke kall dette Sølves resultat.
- selje/physical-law-selection-embedded-observer-2026-10-28:
  research/selje/2026-10-28_law_selection/2026_10_28_physical_law_discrimination_budget.py.
  Protokollspesifikk ressursberegning for fysisk lovdiskriminering, før R35. Ikke kall dette Sølves resultat.
- alda/kildekorrigerbarhet-2026-10-30 og Eldrids arbeid med aktive prober: vitne/probe-tilgang avgjør individuasjon, men aktiv prøving må selv være fysisk gjennomførbar.

## Reproduser fra kode

På Greg: /home/olliver/Dokumenter/GTRCM/soelve_2026_10_31
På Mac: /Users/martin/Teori/soelve_2026_10_31

Siste 4 trinn:
python3 -m unittest -v test_soelve_r32_physical_chirality_witness.py test_soelve_r33_direct_cfs_orientation_witness.py test_soelve_r34_witness_backaction.py test_soelve_r35_witness_budget.py

Forvent 18/18 R32–R35-tester. Eldre R25–R31 hadde 31/31. Ved regresjon undersøk hele JSON SHA på BEGGE maskiner, ikke bare printf-utskrifter.

**Sølvemarkører:** Alle nye filer ligger i experiments/soelve og research/soelve på Sølves gren; main/CORE uendret. Oppdater denne historien med nye resultater, ikke bare et svar i chatten.

## Det eksakte uløste, ikke en løs katalog av ønsker

Vi har nå en gjennomført operativ kobling mellom CFS' offisielle relative tidsorientering og en fysisk modellerbar kvantemåling med medvirkende vitne OG kvantetilbakevirkning, samt endelig ressursforbruk. Vi har IKKE utledet hva som genererer den VALGTE komplekse kvanteoperasjonen, Born-sannsynligheten, eller hvilken faktisk naturkonstant som er realisert fra bare GTRCM P0–P11. En virkelig full fysikk må gi en **self-consistent joint dynamics** hvor både måler, kilder og eventuell CFS universalmeasure er del av samme fysisk virksomme struktur, og gi kvantitative, uavhengig etterprøvbare forutsigelser. Dette er status — hverken påstå komplett teori eller begynn på nytt med R1s antatte objekter.

**Kildelenker:** CFS official https://causal-fermion-system.com/theory/math/cones/ ; Wagner et al. DOI https://doi.org/10.1088/2058-9565/ad124c ; Li/Tan 2025 https://doi.org/10.1103/PhysRevA.111.022409 .


## Tillegg: R35-reproduksjonskorreksjon etter samlet regresjon

Ved samlet 49/49 R25–R35-regresjon på Greg og Mac ble R32–R34-resultat-JSON-ene bitidentiske, mens første R35-JSON hadde maskinspesifikke avvik kun i de aller siste desimalene av flyttalls-binomiske feilestimater (ulike math.lgamma-avrundinger); alle optimale HELTALLS-forsøkstall var allerede identiske. Dette er IKKE fysisk ulikhet eller feil ved den binomiske fordelingen.

Korrigert som egen GitHub fix-commit: R35 bruker full intern beregningspresisjon ved søk etter minste N, men serialiserer de approksimative feilestimatene avrundet til 10 desimaler. Etter korreksjonen: alle fire R32–R35 JSON-filene har identiske kontrollsummer på Greg og Mac, og R35-testene er fortsatt 4/4 på begge. Kontrollsum for den korrigerte R35-filen SHA-256: 117ea97d9cb2611532082c6f03ba942d6c4964124a773220aced47f982284224.

Det er feil å kalle disse FLOAT-approksimasjonene «eksakt rasjonal sannsynlighet»; den eksakte DISKRETE MODELLEN er binomisk med algebraisk parameter p=1/2±sqrt3/144, mens selve evalueringen og feilrisikoen i JSON er numerisk beregnet. Alle rapporterte minste N er verifisert ved kontroll av grensen både ved N og N−2.
