# Roger R28–R30 — Reversible gradbevarende nettverksomkobling og operativ adgang
**GTRCM / Martin Tømmerstigen. 2026-11-03.** **Status:** ONT-motivasjon / valgte REP / eksakt DER / maskin-DEM / NEG / fortsatt OPEN mikrohendelse-GEN.
**Kildepil:** Martin P0–P11 → Eik R13–R16 (valgt lokal F) → Roger R24/R26 (H-gate og oddesyklus-orbits) → Roger R27 (dormant chord) → R28–R30. Andreas' G18/G19 understreker at entydighet alltid er modell- og ressursbetinget. Bevar pilene.

## R28: Omkoble eksisterende bånd, ikke «åpne» ferdigliggende chord
La seks nodebiter på en reell enkel graf med 9 LIVE kanter og 9 fysiske mediatorbiter undergå Eik-H-kontakter på hver faktisk eksisterende kant. Tilgjengelig graf er enten:
- G0 = K3,3: fullstendig bipartitt, 6 noder, 9 kanter, gradsekvens (3,3,3,3,3,3), INGEN trekanter;
- G1: ta bort (0,3) og (1,4), legg til (0,1) og (3,4); de øvrige sju bevares. G1 er sammenhengende, gradsekvens og 9 mediatorkapasiteter er uendret, men den har TO trekanter.

Begge grafene kodes via ett fysisk adjacensregister (valgt kompresjon til én bit t): dette er IKKE en ferdig ekstrakant som venter bak en tilgangsbryter. t endrer hvem de to eksisterende mediatorene kobler sammen. Omkoblingen t↔1-t lar alle seks nodebiter og ni mediatorbiter uendret og er en bijeksjon/involusjon; den må likevel fysisk involvere de FIRE endepunktene. H på hver LIVE kant er orden-4-reversibel, og global nodeparitet er bevart.

Fullverdensrom: 2*(2^6)*(2^9)=**65 536** tilstander, full BFS:
- t frosset: K3,3 gir 6−1+2^10=1 029 H-orbits og G1 gir 2; SUM **1 031**.
- fri t-omkobling: **2** fullorbits, hver med 32 768 tilstander.
- omkobling ved node0==node1: **2**.
- ved node0!=node1: **1 026**, inklusive 1 024 isolerte historisk utilgjengelige kildetilstander.
- ved node0==node3: **1 026**, samme type felle.
- XOR med en spesielt navngitt mediator: **514**, inklusive 512 singletons.
- NEG: t kan skifte navn, men H fortsetter *alltid* å bruke G0-incidensen: **1 029** orbits. En «topologien er endret»-journal uten ny virksom edge-operator er ikke fysisk adgang.

R28 er fremdeles REPRESENTASJON. Å skrive t på en komprimert graf er ikke å generere den fysiske omkoblingshendelsen fra P1a.

## R29: Eksakt nødvendighet og tilstrekkelighet for adgang på orbitnivå
La L0 være familie av allerede eksisterende lokale H-operasjoner ved t=0, og O_i dens nåbarhetsorbits. La L1 ved t=1 være transitive innen hver globale bevarte paritet (R26). La R være en reversibel omkobling som bevarer kilde-/mediatorregister og global paritet, og la vaktpredikatet p(x) være det samme på begge sider av omkoblingen.

**Sats for denne arkitekturen:**
  antall samlede fullverdens-orbits = 2 + antall gamle L0-orbits O_i som mangler ALLE tilstander med p(x)=sant.

**Bevis:** Ved t=1 er hver paritetssektor én nåbar sammenhengende komponent. Enhver L0-orbit som inneholder en tilgjengelig R-kontakt knyttes til denne sektoren. L0-orbits uten R-adgang kan aldri forlate egen orbit. Ingen R-kontakt kan skifte paritet. Det gir nøyaktig formelen, ikke bare en tilstrekkelig heuristikk.

**Korollar:** Hele verden kan få to paritetsorbits iff hver gammel orbit inneholder minst én fysisk nåbar vakt-tillatt tilstand. Det er IKKE krav om at R må kunne utløses umiddelbart fra HVER mikrotilstand.

Bekreftet med TO uavhengige algoritmer for ti ulike vakter: direkte fullverdens BFS på 65 536 tilstander og orbitt-tilgangstelling på 32 768 t=0-tilstander; samtlige stemte.
Særlig NEG: en vakt som er sann BARE i de tidligere 1 024 frosne tilstandene kan frigjøre alle disse, men mangler adgang fra fem store blandede O_i; resultatet blir **7 orbits**, ikke 2.
Dette er presist relevant for RustWorld: at Core kan frigjøre en demonstrert fastlåst tilstand er IKKE bevis for at alle operative lærerregimer kan nå en egenkapasitetsendring.

## R30: En fysisk lokal, representasjonsinvariant vakt fungerer
R28s «node0==node1»-vakt krever at data fra to ikke-tilstøtende noder er tilgjengelige. Det var en gratis sammenlikningskanal dersom den ikke reduseres til reelle lokale kontakter. Korriger ved å bruke **eksisterende felles kant (0,4)**, som er LIVE i G0 og G1, og vakt

  p(x)=[a0 XOR a4 = 1].

Kontrollen er relativ og invariant under global nodekomplementering; den samme fysiske kanten finnes både før og etter R. For en streng fysisk gjennomføring trengs fortsatt en fire-endepunkts kontrollert omkoblingshendelse; en XOR-forutsetning i en modell er ikke et uavhengig målt, gratis atom.

R30 viser ved omvendt, eksakt, DIREKTERETTET minste-kontaktdybde gjennom lovlige H-kontakter:
- fra alle **32 768** gamle G0-kildetilstander kan p bli sann på høyst **4** lokale framoverhendelser. Histogram antall på distanse 0,1,2,3,4: 16 384, 11 200, 5 058, 124, 2.
- fullverdens orbits med lokal forskjell som vakt: **2**.
- motsatt «likhet» langs samme kant: **1 026** orbits; 1 024 tidligere helt frosne t=0-tilstander får ALDRI omkobling.
- «forskjell OG en utpekt mediator=0»: **514** orbits, 512 utilgjengelige gamle tilstander.
- to framover/backward kontaktkoder er fortsatt reversibelt parvis forankret i den representerte fysisk aktive grafen.

**Hovedpoeng:** En lokal, virksom forskjell som allerede ligger på et eksisterende bånd kan være en TILSTREKKELIG KONTROLL for å gjøre hele nettverkets relasjonelle videreføring tilgjengelig — uten å gi en analytiker gratis, fjern observasjon. Men den konkrete operatoren som bruker signalet og omkobler fire endepunkter, er fortsatt en tilført fysisk hypotese.

## Åpne grenser
Dette arbeidet velger fremdeles (a) trebits representasjoner, (b) utgangsgrafen og topologi-alternativet, (c) H-loven, (d) firepunkts-omkobling som mulig hendelse, og (e) vaktpredikat. Ingen virkelig kilde fra naturen er målt, og ingen egen generert statistikk eller klokke er påvist. R29 viser KAN nås, ikke MÅ skje under en fysisk valgt scheduler.

**Full kildekode:** experiments/roger_r28_degree_preserving_topology_rewire.py, roger_r29_exact_orbit_access_criterion.py, roger_r30_local_guard_rewiring_access.py. Alle PASS Greg. Originale Eik/Andreas/RustWorld-filer urørt.
