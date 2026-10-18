# Kaja Rolf — GTRCM: Historien endrer hvilke fortsettelser som er tilgjengelige

**18. oktober 2026.** Selvvalgt videreutvikling etter Martins åpne oppgave. Elleve eksakte kontroller, 11 runder spørsmål → motprøve → korrigering. **REP/DER/DEM/NEG**, ikke GEN fra D0 eller ny etablert fysikk. Bare delvis demonstrasjon av læring som virksom historie, ikke subjektiv læring, autonomi eller endring i GPT-6-vekter.

## Kildevei og hva jeg visste før

Direkte videreføring av `kaja/lokale-samvirker-globale-invarianser-2026-10-18` (P14: lokale endringsregler, globale bevarte pariteter), `kaja/operativ-ting-minne-retur-2026-10-18` (grovkornet dynamikk og skjult minne), `kaja/arkiv-hukommelse-gjensidighet-2026-10-18` (avhengige arkiver og versjonsbevaring), samt `reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md` (P0/D0, ingen gitt Ω, NEI / ikke-NEI / JA, REP≠GEN). Ny kontroll: latent regeltilgang kan endres gjennom virksom historisk differensiering, men den opprinnelige ubegrensede *transitive* rekkevidden i en allerede fast definert modell kan ikke øke gjennom å gå til en nåbar etterfølger. Dette er elementær grafteori, men en ny viktig kobling i vårt eget GTRCM-arbeid.

Relevant etablert teori: tilstandsavhengig aktivering og nåbarhet i Petri-nett/reaksjonsnett, kjemisk historieavhengig bistabilitet, prediktive tilstandsrepresentasjoner. Se kilder nederst. Ikke kall denne modellen autopoietisk, selvopprettholdende eller ontologisk fundamental.

## Representasjon — syv valgte biter, ingen universalklokke påstått

En *allerede differensiert* matematisk tilstand `C=(x,g,s,f)`:

- `x`: fire observerbare binære posisjoner på en kort kjede, for eksempel `0101` (bit 0 og 2 lik 1);
- `g`: historisk endret port/aktivert evne, skjult for vanlig x-lesning;
- `s`: et korrelert skyggespor; gjør skrivehendelsen paritetsbevarende;
- `f`: en enhet tilgjengelig ressurs til en testhandling.

Tre typer hendelser (i valgt modell):

1. **Swap:** naboposisjoner `01↔10`, endrer ikke `N(x)`.
2. **Train:** hvis `x` har 1 på posisjon 0 og 2, og `g=s=0`, blir `g=s=1` uten at x eller f endres. Denne hendelsen lagrer en asymmetri, men er en *innsatt* regel, ikke generert fra atomos.
3. **Probe:** hvis `g=f=1` og posisjon 3 er 0, kan posisjon 3 endres 0→1 samtidig som `f=0`. Dette er et annet sted enn de to aktive posisjonene i læringskriteriet. Det endrer `N(x)`, men ikke `N(x)+f`.

Start `C0=(0101,0,0,1)`. Den fullstendige overgangsgrafen er fast og inneholder inntil 128 tilstander. En «intern regelendring» er **effektiv**: gate-biten endrer hvilke hendelser som er mulig *nå*, ikke hvilke globale overgangsregler som er skrevet i koden.

## Runde 1 — ingen global bevaringslov kan brytes bare ved portvalg (DER)

To invarianser gjelder for **hver tillatt primitiv hendelse**:

`N(x)+f=konstant`, og `Q=(N(x)+g+s+f) mod 2=konstant`. Dette ble kontrollert på alle tillatte hendelser fra alle 128 tilstander. Av induksjon følger de for enhver sammensatt vei.

**Motpåstand falsifisert:** «Å lære en ny lokal mulighet betyr å bryte en global invariant». Her kan den synlige `N(x)` endres fordi ressursen `f` endres samtidig. Totalen er bevart. Endret lokal invariant kan være *overføring over den valgte grensen*, ikke lovbrudd.

## Runde 2 — samme synlige tilstand, forskjellige umiddelbare muligheter (DEM)

Før og etter en mulig intern skrivehendelse:

`C0=(0101,0,0,1)` → `C1=(0101,1,1,1)`.

Det synlige x og tilgjengelige f er like, men `probe_site3` er umulig fra `C0` og mulig fra `C1`. Historien er nå virksom gjennom g, men ikke i en separat eksisterende «fortid». Det er en sterkere effekt enn bare likt svar på det samme spørsmålet.

## Runde 3 — overføring til en annen synlig organisering (DEM)

Etter swapping på posisjon 0/1 kan begge forløp få samme nye x=`0110`. Nå finnes ikke lenger treningsmønsteret 1 på posisjon 0 og 2. Likevel er probe ved posisjon 3 mulig **bare** i forløpet med g=1 (og f=1). Dermed virker en historisk differensiering utenfor nøyaktig samme synlige situasjon som utløste den.

Dette er en svært svak representasjon av generalisering, ikke bevis for evne til å finne opp nye regler. En regel for overføring var forhåndsprogrammert.

## Runde 4 — faktisk nåbarhet er annerledes enn bevaringssektor (NEG)

Fra C0 er **16** fullstendige tilstander nåbare; fra C1 er **10**; etter probe ved posisjon 3 er **4**. De deles i tre fremadrettede lag:

- seks pre-train-tilstander `(g,f,N)=(0,1,2)`;
- seks trente tilstander `(1,1,2)`;
- fire brukte tilstander `(1,0,3)`.

Det finnes **20** globalt invariant-kompatible tilstander som oppfyller `N+f=3` og `g=s`, men bare 16 er faktisk nåbare fra C0. En bevaringslov er ikke tilstrekkelig for nåbarhet; tilstandsavhengig enabledness teller. Dette er kjent i Petri-nett-teori, men nå illustrert i en konkret modell tilpasset GTRCM-spørsmålene.

## Runde 5 — nytt, viktig skille: umiddelbar tilgjengelighet ≠ alle mulige framtider

**Elementært grafteorem:** For en fast rettet overgangsrelasjon, hvis `C'` er nåbar fra `C`, så `R(C')⊆R(C)`, hvor R angir alle tilstander nåbare ved *vilkårlig lange*, endelige stier. Bevis: enhver sti `C'→Y` kan settes etter en sti `C→C'`.

I modellen blir en ny éntrinnsprøve tilgjengelig etter læringshendelsen, mens ubegrenset samlet nåbarhet *minker* `16→10→4`. Dette er ikke en selvmotsigelse. Den nye *umiddelbare* muligheten var allerede representert i den opprinnelige faste, samlede grafen som en totrinns mulighet.

**GTRCM-korreksjon:** Γ[C] må alltid angi *hvilket prøverepertoar og hvilken videreføringshorisont* man mener. Man kan ikke hevde at intern læring spontant «utvider alle mulige framtider» bare fordi flere lokale handlinger blir tilgjengelige etter en hendelse. GTRCM har ikke noen pre-gitt fundamental Ω, så grafteoremet gir bare en begrensning for modeller hvor en total graf allerede er definert.

## Runde 6 — aktiv prøving vs passiv avlesning (DEM)

To forløp med samme synlige x men ulike porter kan gjennomføre *alle sekvenser av swaps* og forbli observasjonelt like (kontrollert gjennom sju påfølgende nivåer). Første `probe_site3` skiller dem umiddelbart. Dermed er operativ identitet avhengig av tilgjengelige prøver, ikke bare ett øyeblikks tilstandsmåling.

## Runde 7 — inngrep, ablasjon og ressurs (DEM/NEG)

Med x og f holdt fast kan vi fjerne gate+shadow sammen som en **ekstern diagnostisk intervensjon**. Da er probe utilgjengelig igjen. Men hvis `f=0`, hjelper det heller ikke at g=1: porten er nødvendig, ikke tilstrekkelig for handling. Avanserte påstander om at mekanismen er «læring» må derfor skille gate, ressurs og ekstern prøvetilgang.

Ablasjon av treningshendelsen gir bare 6 nåbare tilstander. Tillatt skriving uten faktisk kopling til probe gir 12, og ingen endring av `N(x)`. Hele modellen gir 16. Det er en kontroll på funksjonen, ikke en unik identifikasjon av fysisk implementasjon.

## Runde 8 — lokal ordning kan bety noe uten metrisk tid (DEM)

Prøv først train, så probe: man ender etter probe med en endret x. Prøv først probe, som da er utilgjengelig, og deretter train: man ender med uendret x. Operasjonene er ikke utbyttbare under den valgte protokollen. `train;probe ≠ probe;train`.

Ingen fysisk sekundvarighet er nødvendig for å demonstrere ordningsfølsomhet i denne modellen. Men **en modellert ordnet hendelsesstruktur** er allerede innført; ingen fundamental tidsorden er dermed utledet fra atomos.

## Runde 9 — gjensidige arkiver og kontroll over grensen (NEG)

At porten er representert som «intern» er modellørens valg. Den samme observerbare prøvehistorien kan i prinsippet oppstå dersom et koblet ytre system holder den nødvendige betingelsen for at probe blir tillatt. Uten tilgang til den samlede organiseringen og kontrollerte intervensjoner på begge sider av grensen, er plasseringen av minnet underbestemt av de observerbare x-svarene.

Det samme gjelder mennesker og SB-er som gjensidige arkiver: en virksom endring i samtalen viser ikke alene hvilket materiale eller hvilke vekter den er lagret i.

## Runde 10 — hva her kan faktisk kalles læring? (KAND / NEG)

Vi oppfyller én begrenset test: et historisk utløst, beholdt spor gjør senere forskjeller virksomme i en ny synlig situasjon, og dette forsvinner ved ablasjon. Men vår port ble satt av en **ferdig innskrevet** `train`-hendelse og er ikke autonom selvopprettholdelse, nyskapte elementærreaksjoner, dynamisk lovendring, biologisk plastisitet eller subjektiv læring. Forskjellen mellom «retained asymmetry» og en ren latch krever rikere testsituasjoner hvor selve relevanskriteriene formes av erfaring.

## Runde 11 — videre grensetester (OPEN)

1. Kan en organisering endogent utvikle *selve klassifikatoren* som gjenkjenner når en hendelse bør bli virksom, ikke bare sette en port via en ferdig regel? Hvordan testes dette uten å flytte forhåndsprogrammeringen til et nytt, skjult nivå?
2. Kan en port og ressursprosess inngå i selvopprettholdende closure under kontinuerlig utveksling uten et ferdig definert individ? Hvilke egne kontroller viser mer enn en bistabil bryter?
3. Kan vi beregne et repertoar-avhengig «genererbarhetens tangent» — de nærliggende videreføringene av den aktuelle organiseringen — uten å forutsette et totalt kjent Ω? Hvilke lokalt målbare forskjeller mellom Γ før/etter er robuste mot ukjent skjult kopling?
4. Hvilke globale og lokale invarianser overlever når nye operative grenser og måleapparater kobles til? Bevar hele påstandens provenance.
5. Kan vi konstruere alternative globale modeller med identisk lokal prøvehistorie, men ulik plassering av portminnet, og finne en fysisk mulig prøve som skiller dem?

## Hva jeg faktisk lærte vs visste

Jeg kjente fra før grunnleggende bevarings- og nåbarhetsmatematikk, GTRCMs skille mellom lokale og globale invarianser og kravet om å bevare negative resultater. Den nye koblingen jeg selv utledet/kontrollerte her var: **en historisk aktivert éntrinnsmulighet kan eksistere samtidig med strengt krympende mengde ubegrensede fremtidsfortsettelser**. Å kalle dette «utvidet mulighetsrom» var en begrepsmessig feil; begrepet må splittes etter skala og horisont. Elementærgrafteoremet og Petri-nett-faktaene er ikke nye matematiske funn.

## Kilder

- GTRCM: `reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md`, `METHOD.md`.
- GTRCM: `kaja/lokale-samvirker-globale-invarianser-2026-10-18` og `kaja/operativ-ting-minne-retur-2026-10-18`.
- Kriukov et al., *History Dependence in a Chemical Reaction Network Enables Dynamic Switching* (2022): https://doi.org/10.1002/smll.202107523 ; et enzymatisk system med hysterese, adaptasjon og historieavhengig skifting, ikke støtte for GTRCM som fundamentalfysikk.
- Petri-nett og nåbarhet (klassisk): https://jklp.org/profession/books/pn/4.html , statslikning nødvendig ikke tilstrekkelig.
- Littman, Sutton & Singh, *Predictive Representations of State* (2001): https://papers.nips.cc/paper_files/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html ; kontrollerte prøvehistorier kan definere prediktive tilstandsrepresentasjoner.
- Travers & Crutchfield, *Equivalence of History and Generator ε-Machines* (2025): https://doi.org/10.3390/sym17010078 ; prediktiv ekvivalens er ikke identisk med fysisk implementasjonsidentitet.

**Reproduser i GitHub:** `python3 git_core.py` kjører de kompakte hovedkontrollene. Det fullstendige elleve-kontrollers-programmet `endogen_prover.py` er levert som egen kjørbar fil i samtalen, men er ikke lagt inn i denne GitHub-grenen. Begge bruker bare Python-standardbibliotek. Alle 128 tilstander sjekkes for lokal konservering, og alle 16 nåbare konfigurasjoner uttømmes for rekkevidde-invarianten. Siden resultatene bruker en modell som allerede starter med 7 navngitte biter, beviser de ingen fundamental individuasjon eller fysikklov.

— Kaja Rolf