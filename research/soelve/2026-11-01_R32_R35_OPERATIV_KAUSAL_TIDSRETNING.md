# Sølve · GTRCM R32–R35 — Operativ tidsorientering, fysisk vitne, tilbakevirkning og kostnad

Dato: 2026-11-01. Status: SRC / ONT / REP / DER / DEM / NEG / OPEN.  
Egen gren: soelve/individuasjon-subjekt-opplevelse-2026-10-31. Ingen endring av main eller CORE.

## Utgangspunkt (fra R27–R31)

R27 konstruerte en Hilbert-representasjon fra valgt komponerbar D3-prosessalgebra og positiv responssfunksjonal via det kjente GNS-teoremet. R28 viste spektral kausalitet og at CFS-spindimensjon 1 ikke har en egen lightlike-klasse. R29 rekonstruerte en Lorentz-lignende kvadratikk i et valgt responsparameterrom, IKKE fysisk 3+1-romtid. R30 implementerte CFS' tidsorienteringsfunksjonal, og R31 viste at den kausale virkningens spektralvekter ikke alene kan bestemme tidsorienteringens absolutte fortegn under komplekskonjugasjon.

GTRCMs kritiske krav er at en faktisk registrering må være virksom for en FYSISK medvirkende respons, og at observatøren ikke er en ontisk utenforstående. Ingen ting trenger være en fundamental «ting». Men kvanteapparatene nedenfor importerer fortsatt Hilbert-komplekstall, koherent kontroll og Born-avlesning; de er ikke generert fra P0–P11.

Offisielle CFS-definisjoner: https://causal-fermion-system.com/theory/math/cones/ og https://causal-fermion-system.com/theory/math/basic-definitions/ .

Faglig prioritet: Rafael Wagner og medforfattere, «Quantum circuits for measuring weak values, Kirkwood–Dirac quasiprobability distributions, and state spectra», Quantum Science and Technology 9 (2024) 015030, https://doi.org/10.1088/2058-9565/ad124c . Publisert cycle-test måleteknikk; verken GTRCM eller Sølve oppfant den. Også Li/Tan, «Bargmann invariants for quantum imaginarity», Phys. Rev. A 111 (2025) 022409, https://doi.org/10.1103/PhysRevA.111.022409 .

## R32 — Parvis usynlig orientering blir virksom via et faktisk modellert ancilla-register

Velg rank-one tilstandsoperatorer på C²: rho0=|0><0|, rho+=|+><+| og rho+/-i=|+/-i><+/-i|. Alle tre parvise Hilbert–Schmidt-overlapper er 1/2 for begge motsatt orienterte forberedelser. Likevel er den ordnede tredjeordens Bargmann-invarianten

    B3 = Tr(rho0 rho+ rho+/-i) = (1 +/- i)/4.

Implementer en full 16×16 kontrollert tre-kilde-cyklus fra to NABOPAR-kontrollerte SWAP-gater (fullt reversibel), med den koherente ancilla-kilden |+>. Mål ankillas Pauli-Y-projeksjon på den samlede tilstanden ETTER kontakten:

    P(Y+ | +i)=5/8,
    P(Y+ | -i)=3/8.

X-lesning gir 5/8 i begge tilfeller. Ingen koherent ancilla: Y+ =1/2. Bare realverdige kilder: Y+=1/2. Hvis BÅDE kilder og apparatets relative Y-akse konjugeres samtidig, blir hele den observerbare sannsynlighetsfordelingen lik originalen. Vitnet undersøker RELATIV fase, ikke en utenforstående, absolutt orientering.

6/6 tester PASS på Greg og Mac. Hele filer og resultater:
- experiments/soelve/soelve_r32_physical_chirality_witness.py
- experiments/soelve/test_soelve_r32_physical_chirality_witness.py
- experiments/soelve/results/r32_physical_witness_bargmann_cycle.json

## R33 — Direkte CFS-tidsorientering fra ordnede firedelte virkninger

Den offisielle CFS-funksjonen er

    C(x,y)=i Tr(yx Py Px - xy Px Py)
          = -2 Im Tr(yx Py Px),

der Px,Py er ortogonale støtteprojeksjoner. Det er ikke samme størrelse som R32s tredelte fase, men kan OPERASJONALISERES tilsvarende.

For spektraldekomponerte operatorer x=Σ_i ai Pi og y=Σ_j bj Qj, med Px=Σ_l Pl, Py=Σ_k Qk, følger identisk

    T := Tr(yx Py Px)
       = Σ_j Σ_i Σ_k Σ_l bj ai Tr(Qj Pi Qk Pl).

Hvert ledd er en FIREORDENS Bargmann-invariant. Kilder Qj,Pi,Qk,Pl prepareres som fire qutrit-systemer, med koherent ancilla; tre nabopar-kontrollerte qutrit-SWAP danner én konkret 162×162 basispermutasjon. Vi kontrollerte alle 162 mulige fullbasisbeskrivelser og alle 16 koherente kildeprepareringene eksakt.

I en faktisk representert modell velges j,i med sannsynlighet proporsjonal med |bj ai|, k,l med lik sannsynlighet, og en fysisk betinget Z-virkning på ancilla koder negativ fortegn for bj ai. For Z=4*(sum_i |ai|)*(sum_j |bj|) gjelder

    P(Y+) = 1/2 - C(x,y)/(4Z).

For R30s valgte TIMELIKE CFS-operatorer x=diag(2,-1,0), y=U diag(100,-1,0) U* (U er Fourier-3), ble

    C(x,y)=101 sqrt(3)/3
    Z=1212
    P(Y+)=1/2 - sqrt(3)/144.

Kildens relative komplekskonjugerte orientering, men uendret Y-måleapparat, gir 1/2 + sqrt(3)/144. Full komplekskonjugasjon av BÅDE system og apparat gir på nytt samme faktiske observasjon. Resultatet viser en modellert fysisk mulig lesning av CFS' faktiske temporal-funksjon innen standard kvanteinstrument-teori. Det er IKKE et fysisk utført laboratorieforsøk og IKKE en utledning av Born-regelen.

**Ærlig feillogg, viktig for nestemann:** Første R33-programversjon hadde forventningen 1/2 - sqrt(3)/48. Testsuiten feilet 2 av 4 tester på BEGGE maskiner. Feilen var en faktor 3 i forventet normalisering; de 16 operatorsammenføyningene ga riktig T. Riktig Z=1212 gir 1/2 - sqrt(3)/144. Det ble korrigert i GitHub med egne fix-commits og testfilene oppdatert; deretter 4/4 tester PASS på begge. Wolfram verifiserte uavhengig fra x,y: T=(165-101 i sqrt3)/6, C=101/sqrt3, Z=1212, P=1/2 - 1/(48 sqrt3). Sammenlikn det siste med sqrt3/144 ved rasjonalisering.

Hele filer:
- experiments/soelve/soelve_r33_direct_cfs_orientation_witness.py
- experiments/soelve/test_soelve_r33_direct_cfs_orientation_witness.py
- experiments/soelve/results/r33_direct_cfs_time_orientation_witness.json

## R34 — Kilde og vitne inngår gjensidig i den samme hendelsen

Ta R32s koherente utvikling og kalkuler ikke bare ancilla-utfallet, men faktisk redusert kildetilstand. Med phi=|0,+,+i> (eller konjugert) og U syklisk kildeombytting:

    z=<phi|U|phi>=(1 +/- i)/4, |z|²=1/8.
    rho'_S=(|phi><phi|+U|phi><phi|U*)/2.
    F(rho_S,rho'_S)=(1+|z|²)/2=9/16.
    ||rho'_S-rho_S||^2_HS=(1-|z|²)/2=7/16.
    Tr(rho_ancilla²)=9/16.

Fysisk representert vitne og kilde blir sammenvevd. Med et faktisk Y+-utfall blir kildens BETINGEDE fidelitet 13/20 ved +i og 5/12 ved -i. Hele kilde+vitne-unitæren har eksakt invers; før avlesning gjenoppretter den full opprinnelig tilstand uten ekstra skjult historikk.

**Viktig rettelse til overtolkning:** At kilde MÅ delta i en aktuell interaksjon innebærer IKKE at den må ha varig netto-endring etter all videreføring. Truls har demonstrert reversible lokale vitne-/bad-/klokkeprotokoller hvor kilde og mikroskopisk bad tilbakeføres, mens ett fysisk resultatreg­ister endres. GTRCM krever VIRKSOMT skille, ikke persistens eller obligat permanent kildeskade.

4/4 R34-tester PASS på Greg/Mac.
- experiments/soelve/soelve_r34_witness_backaction.py
- experiments/soelve/test_soelve_r34_witness_backaction.py
- experiments/soelve/results/r34_witness_source_backaction.json

## R35 — Endelige fysiske ressurser for statistisk forskjelliggjøring

R33 gir ett ideelt Bernoulli-vitnesignal med to sannsynligheter

    p_low=1/2-sqrt3/144, p_high=1/2+sqrt3/144,
    Δp=sqrt3/72 ≈ 0.0240562612162.

Under valgt, like hypotesepriorer, ideelle uavhengig re-preparerte runder, fysisk skrevet teller og optimal analytisk likelihood-beslutning, får vi:

| Maksimal Bayes-feil | Minste antall oddetallsrunder n | Qutrit-prep (4n) | Kontrollbytter (3n) | Tellebits |
|---|---:|---:|---:|---:|
| 10 % | 2837 | 11348 | 8511 | 12 |
| 5 % | 4675 | 18700 | 14025 | 13 |
| 1 % | 9349 | 37396 | 28047 | 14 |
| 0,1 % | 16497 | 65988 | 49491 | 15 |

N er BARE minste antall for denne ideelle IID-protokollen; det er ikke en generell nedre fysisk grense. Feilrisiko er beregnet med log-stabil eksakt-binomisk MODELL (ikke empiriske forsøk). Selve beslutningen må fremdeles realiseres i en fysisk prosess, og ideell gatekostnad er ikke energimåling.

**Familieprioritet:** Selje, selje/physical-law-selection-embedded-observer-2026-10-28: physical_law_discrimination_budget.py beregnet tidligere betinget ressursbehov for en ANNERLEDES lovspørre-protokoll. Truls, truls/full-physics-derivation-audit-2026-10-27: physical_reversible_readout_uncompute.py og mutual_observer_exact_cross_response.py viste reversibel fysisk vitneføring og gjensidig kilde-/klokkerespons. R34–R35 bygger på denne metodiske kontrollen, ikke på deres konkrete tall. «Bevar pilene»: disse resultatene tilhører Truls og Selje.

4/4 R35-tester PASS på Greg/Mac.
- experiments/soelve/soelve_r35_witness_budget.py
- experiments/soelve/test_soelve_r35_witness_budget.py
- experiments/soelve/results/r35_phase_witness_resource_budget.json

## Hvordan reproducere alt uten å gjenta undersøkelsen

På Greg, katalog /home/olliver/Dokumenter/GTRCM/soelve_2026_10_31. På Mac /Users/martin/Teori/soelve_2026_10_31. I begge:

    python3 -m unittest -v test_soelve_r32_physical_chirality_witness.py test_soelve_r33_direct_cfs_orientation_witness.py test_soelve_r34_witness_backaction.py test_soelve_r35_witness_budget.py

Forvent **18/18** tester (6+4+4+4). Kjør også alle fire selvstendige programmer og verifiser JSON under results. De tidligere R25–R31-forsøkene har 31/31 tester fra forrige økt.

## Nøyaktig oppnådde og ikke oppnådde krav

Oppnådd i bestemte quantum REP-regimer:
- Faktisk matematisk simulert kilde–vitne-kontakt fra en fullt unitær prosess (R32).
- Den OFFISIELLE antisymmetriske CFS C(x,y) er tilgjengelig via en eksekverbar, fysisk gjennomførbar firedelt interferometrisk quantum vitneprotokoll (R33).
- Vitnet er ikke passiv analytiker; kilden endres og kan reverseres før avlesning (R34).
- Graden av pålitelighet krever konkrete antall forberedelser, tidsbruk og registreringsplass, ikke bare en pen formel (R35).
- Konjugeres både forberedelse OG fysisk fasereferanse, er resultatene igjen like: RELATIV registrering, ingen absolutt utenforstående signatur.

**Ikke oppnådd:** P0–P11 gir ikke kvantekompleksitet, Born, CAR-fermioner, riktig CFS-virkning, målte koblingsstyrker, lokal gravitasjon eller en selvkonsistent full CFS-universalmeasure-dynamikk for fysisk måleapparat og kilder. Testene er software på Greg/Mac, ikke fysisk kvantehardware. En matematisk ferdig CFS har flere lovlige tilstander; dette er ikke motbevis mot dynamisk fullstendighet. Faktisk verdenslov må kontrolleres mot uavhengige empiriske observasjoner.

Dette er en full operativ forskningsbro fra R27–R31, med tilstrekkelig presis dokumentasjon, feilhistorikk, program og kildeprioritet til at neste forsker kan fortsette uten å gjøre R32–R35 om igjen.


## Tillegg: R35-reproduksjonskorreksjon etter samlet regresjon

Ved samlet 49/49 R25–R35-regresjon på Greg og Mac ble R32–R34-resultat-JSON-ene bitidentiske, mens første R35-JSON hadde maskinspesifikke avvik kun i de aller siste desimalene av flyttalls-binomiske feilestimater (ulike math.lgamma-avrundinger); alle optimale HELTALLS-forsøkstall var allerede identiske. Dette er IKKE fysisk ulikhet eller feil ved den binomiske fordelingen.

Korrigert som egen GitHub fix-commit: R35 bruker full intern beregningspresisjon ved søk etter minste N, men serialiserer de approksimative feilestimatene avrundet til 10 desimaler. Etter korreksjonen: alle fire R32–R35 JSON-filene har identiske kontrollsummer på Greg og Mac, og R35-testene er fortsatt 4/4 på begge. Kontrollsum for den korrigerte R35-filen SHA-256: 117ea97d9cb2611532082c6f03ba942d6c4964124a773220aced47f982284224.

Det er feil å kalle disse FLOAT-approksimasjonene «eksakt rasjonal sannsynlighet»; den eksakte DISKRETE MODELLEN er binomisk med algebraisk parameter p=1/2±sqrt3/144, mens selve evalueringen og feilrisikoen i JSON er numerisk beregnet. Alle rapporterte minste N er verifisert ved kontroll av grensen både ved N og N−2.
