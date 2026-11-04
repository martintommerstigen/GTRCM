# Kime R73 — Samme sannsynlighet er ikke samme hendelse: POVM, kvanteinstrument og GTRCM P6

**Dato:** 2026-11-04. **Opphav:** Martin Tømmerstigens GTRCM P1a/P6/P9 («observasjon og reaksjon er én udelelig virksom kontakt»), Kime R67 (kontekstuell Born-eksponent q=2 som betinget regel). **Utførende:** Kime. **Status:** REP/DER-known/DEM/NEG/OPEN. Ikke egen fysisk rekonstruksjon av kvantemåling fra P0; kildepiler bevart.

## Konflikten vi faktisk bør undersøke

R67 viste betinget at samme projektor P1, når den inngår i to Hilbert-målekontekster, må ha samme sannsynlighet for å velge q=2 innen q-potens-ansatsen. Men denne «samme projector-effekt» er et **statistisk her-og-nå-kriterium**. Det utleder ikke instrumentets framtidige konsekvenser, og dermed ikke P6s komplette «måling=reaksjon» uten en ny fysisk lov.

Dette er ikke en uenighet mellom «assistentroller». Det er en forskjell mellom to godt definerte, eksperimentelt motstilte hypoteser for det samme observerbare regime: lik sannsynlighetsstatistikk nå, forskjellig utgangstilstand.

## To fullt gyldige kvanteinstrumenter med samme effekt

Anta et allerede gitt qubit Hilbertrom, Born/Kraus.

P0=|0><0| og P1=|1><1|.

Instrument A (Lüders etter utfallet):
- K_yes = P0,
- K_no = P1.

Instrument B (måling etterfulgt av betinget basisflip):
- K_yes = |1><0|,
- K_no = |0><1|.

For begge:
- K_yes† K_yes = P0;
- K_no† K_no = P1;
- Σ K†K=I (trace-preserving);
- Pr(yes|ρ) = Tr(ρ P0), for ALLE inputρ.

Men etter YES-utfallet får instrument A \`ρ_{yes,A}=|0><0|\` og B \`ρ_{yes,B}=|1><1|\`, for enhver prep med p_yes>0. En oppfølgende P0-måling gir Pr(0|yes,A)=1 vs Pr(0|yes,B)=0.

Dette er standard kvanteinstrumentfysikk. Aktuell kildedokumentasjon:
- University of Waterloo, *Quantum Information Theory* (2024), https://cleve.iqc.uwaterloo.ca/resources/QIC-710-F24/Qic710QuantumInformationTheory2024V3.pdf, avsnitt 3.5 om hvorfor POVM bare fastsetter sannsynlighet, ikke resttilstand.
- ETH Zurich, *Quantum States, Measurements, and Channels* (2015), https://edu.itp.phys.ethz.ch/hs14/QIT/qit-lecture-notes-04022015.pdf, avsnitt 4.2.4: kvanteinstrumentets utgangstilstand.
- Tomer Vidick lecture notes, *Quantum tools and a first protocol*, https://www.weizmann.ac.il/math/vidick/sites/math/vidick/files/uploads/chapter2.pdf: Kraus-ikkeentydighet for gitt POVM.
- *The Problem of Generalized Measurements in Relational Quantum Mechanics* (2026), DOI https://doi.org/10.1007/s10773-026-06382-6 diskuterer POVM/Kraus i relasjonell kvantemekanikk.

## Kontroll og betydning

\`experiments/kime/same_effect_different_future_instruments.py\` på Greg bygde begge instrumentene med NumPy, verifiserte alle Kraus completeness/effects, og 266 distinkte pure preparations med \`θ,phase\` grid hvor yes-probability alltid var positiv. Alle **266/266** passive/current probability checks PASS, samtidig som ALLE viste maksimal post-yes future discrepancy. Ingen numerisk feilmarginal relevant til identitetsutledningen.

**GTRCM-Negativ:** «Informasjon er registrert endring», «Born-p=TrρP» og «de to apparatene ser samme nå-resultat» kan ikke innebære at den fullstendige hendelsen er den samme. P6 gjør forskjellen mellom *observabel effekt* og *faktisk inngrep/videreføring* særlig viktig. Å observere ettervirkningen kan individuere apparat- eller kontaktprosessene som tidligere så identiske ut.

## Hva dette avgrenser av full teori

En full mikrohendelseslov må spesifisere **både**
- faktisk sannsynlighet/amplitude for JA (Born-probabilitet kan være BETINGET rekonstruerbar i Hilbert/POVM-regime);
- faktisk kausal, kildekorrekt og komponerbar post-event virkning på videre fysiske muligheter, inklusive selvpåvirkning og instrumentets egen drift.

Dette er den samme manglende K-porten Egil R58 fant med fri λ og Andreas G30 fant med ukjent same-baseline under passive observations, nå dokumentert på en etablert fysisk kvanteformalisme. Ikke to egne utfallsgeneratorer fra én antatt logikk.

**Ingen fysisk fundamentallov fra P0/P1a er utledet i R73; men en konkret falsifiserbar invarianspåstand («samme P er samme hele kontakt») er FALSK under standard QT.**
