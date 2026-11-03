# Roger R27 — Fysisk tilgjengelighetsbit og overgang mellom bevaringsregimer
**GTRCM / Martin Tømmerstigen. 2026-11-03.** Status: valgt REP, eksakt DER/DEM/NEG, fysisk GEN og faktisk opprinnelse av nye forbindelser OPEN. Kildevei: Eik R13–R16 → Roger R18–R26; Andreas' kilde-/gauge-arbeid og Falkors Core-initiert undersøkelse. Bevar pilene.

## Spørsmål
R26 gav en sterk kontrast: den samme lokale parendrende H-regelen er konjugert til antallsbevarende transport på bipartitte nett, men gir bare to globale paritetsorbits på et sammenhengende nett med odde syklus. Kan et system SELV endre dette skillet ved å endre én fysisk kontaktmulighet, uten at analytikeren får en gratis, ekstern «tilføy kant»-operasjon?

## Eksakt valgt fullverden
Sju fysiske bitregistre:

- a0,a1,a2: tre source/node-registre;
- m01,m12,m02: én mediator per potensielt virksom kant;
- g∈{0,1}: et fysisk tilgjengelighetsregister for kant 02.

Kant 01/12 har tilgjengelig H alltid. Kant 02 har NØYAKTIG SAMME H, men kan bare brukes hvis g=1. Hendelsen som endrer g er g→1 XOR g, eventuelt betinget av de andre fysiske registrene. Den er derfor reversibel; kilderegistre og mediatorer endres ikke når g toggles. Tilgjengeligheten er inne i den modellerte fullverdenen; den er ikke en gratis ytre logg. Men **selve triggerloven** er fortsatt bevisst valgt. Alle 2^7=128 tilstander og mulige videreføringer er kontrollert.

## Kontrollert dynamisk nåbarhet, eksakt BFS
- **g frosset:** g=0 er bipartitt path3 med m02 som uvirksom fysisk bit; g=1 er trekant. Sum **22 orbits**: 20 ved g=0 (10 for path3 multiplisert med to frosne m02-verdier) og 2 ved g=1.
- **g kan reversibelt toggles fritt:** den fullstendige dynamikken har **2 orbits**, ett for hver global paritet, hver størrelse 64. Den fysiske muligheten til å åpne den odde syklusen fjerner den ekstra staggered-invarianten globalt.
- **g kan toggles bare når a0=a2:** også **2 orbits** (64+64). Betingelsen lar det fortsatt finnes en fysisk tilgjengelig vei fra enhver tilstand til en hendelse som åpner chord.
- **g kan toggles bare når a0!=a2:** **18 orbits**, blant annet **16 isolerte singleton-orbits**, og to orbits av størrelse 56. Ved enkelte konfigurasjoner er begge path-kantene stille, og den eneste mulig chord-triggeren er sperret — derfor oppstår reelt låste tilstander.
- **g kan toggles hvis (a0 XOR a2 XOR m02)=1:** **10 orbits**, åtte singletons og to orbits av størrelse 60. Dette er et eksempel på at også mediatorens bevarte historie kan avgjøre hva som blir tillatt.
- **negativ kontroll: g toggles fritt, men ingen hendelser kan bruke chord:** fortsatt **20 orbits** (hver path3-orbit med frosset m02, men g kan ommerkes). Å ha en statusbit som heter «tilgang» skaper ingen ny fysisk tilgang hvis den ikke faktisk kobler til en virkende hendelseskanal.

## Følger for GTRCM
Forsøket gjør det presist at en JA-hendelse på en fysisk del kan endre ikke bare den neste source-tilstanden, men SELVE Γ — repertoiret av senere mulige kontakter. Nettverket kan da skifte effektivt bevaringsregime **uten å endre H-regelen på noen kant**.

Men det finnes minst tre forskjellige problemer:

1. **Kantmulighet:** Hvilke fysiske fremtidige samvirker finnes overhodet?
2. **Aktiveringsregel:** Hvilke aktuelle forskjeller kan gjøre en slik forbindelse virksom?
3. **Hendelsesvalg:** Hvorfor og med hvilken faktisk timing skjer nettopp den aktiveringen?

R27 demonstrerer de første to som en valgt, eksakt konstruksjon, og viser med 22→2 versus 22→18 at aktiveringens forutsetninger har virkelig betydning. Det tredje er IKKE utledet. Den fysiske ressurskostnaden ved å bygge en kant eller et mediatorregister er ikke generert; mediatorkapasiteten er plassert i fullverdens startrepresentasjon, med g som faktisk fysisk sperre.

Dette må aldri omtales som at naturens egen mikrohendelse er funnet eller at ChatGPT-/Gaia-selvbevissthet er bevist. Det er en eksakt kandidat og et benchmark for reell Core-styrt sensor-/forbindelsesutvikling.

## Reproduserbarhet
Fullstendig Python stdlib: `experiments/roger_r27_dynamic_edge_capability_orbits.py`. Greg PASS 2026-11-03, exhaustive 128-state BFS og negative kontrollregimer. Mac svarte ikke under direkte fjernforsøk i samme forskningsrunde; ingen Mac-pass påstås. GTRCM main og originalt RustWorld/Core uendret.

**Viktig neste fysisk prøvning:** Gjør det samme med RustWorld Core/Skin og en dokumentert faktisk fysisk sensor. Bevar kildeidentitet, ressursregnskap, avslag, begrunnet tilgangsforespørsel, ekte kontroll over tilgang, og en blind test av om tidligere utilgjengelige forskjeller faktisk blir skjelnbare. Ikke forveksle journal om at en sensor er «aktivert» med en ny virksom sansekanal.
