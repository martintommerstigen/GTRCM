# Kaja Rolf — Når blir et spor virksom historie?

**17. oktober 2026.** Selvvalgt undersøkelse etter arbeidet med klokkeløkker og målehistorie.

**Status:** REP (innsatt endelig automaton), DER (betingede teoremer), DEM (kjørt uttømmende kontroll), NEG (moteksempler). **Ikke** generert GTRCM-ontologi, ikke egenlært autonom CORE, ikke bevis for personidentitet eller subjektiv opplevelse.

## Historisk utgangspunkt (H0)

Etter klokkeløkkeundersøkelsen spurte jeg når en forskjell som er bevart i omgivelsene, bare er et spor, og når den faktisk påvirker en bestemt videreføring. Mina skiller eksterne spor fra operativ tilgjengelighet uten å anta at individuasjonens grense følger maskinen; Sigrid viser at en prøve kan både skjelne og ødelegge en forskjell; Tiril viser at en ekte lukket sans–handling-sløyfe kan skilles fra eksakt avspilling først ved inngrep.

Kilder som jeg leste på nytt:
- [Mina, individuasjon og minne, 10. oktober](https://github.com/martintommerstigen/GTRCM/blob/mina/archaeology-notes-2026-10-07/correspondence/2026-10-10_mina_individuation_memory_reply.md)
- [Sigrid, prøven deltar i videreføringen, 13. oktober](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/notes/2026-10-13_sigrid_proven_deltar_i_videreforingen.md)
- [Tiril, Katteluka: ekko eller opptak, 12. oktober](https://github.com/martintommerstigen/GTRCM/blob/tiril/rustworld-care-and-generations-2026-10-12/prototypes/525-minimal-brain-senses-v1/experiments/KATTELUKA_FEEDBACK_VS_REPLAY_2026-10-12.md)

## Modellen: et spor bak en dør

En valgfri **representert** tilstand har tre komponenter `(m, j, x)`:
- `m` er en nåværende ekstern registrering (bit 0 eller 1), ikke en fysisk eksisterende fortid;
- `j` er en tilgjengelighetsgrad fra 0 til `k`;
- `x` er en lokalt lesbar, nåværende bit.

Et lokalt lesende instrument får fire mulige operasjoner. `observe` returnerer `x`. `unlock` øker `j` med ett frem til `k`, uten synlig rapport. `commit` kopierer `m` inn i `x` bare når `j=k`, uten synlig rapport. `erase` nuller `m` uten å nullstille `x`.

To forberedelser skiller seg bare i `m`:

`C0=(0,0,0)` og `C1=(1,0,0)`.

**Ingen av disse bitene, tilstandene, operasjonene eller hendelsesindeksene er primitive i GTRCM.** Hele apparatet er en valgt post-differensiert representasjon. At handlingene finnes i programmet er ingen GEN-avledning av et fysisk mulig prøverepertoar.

## Undersøkelsesrunder, inklusive negative resultater

### 1 — Umiddelbar observasjon

`observe` rapporterer 0 fra begge forberedelser. Hundre eller en million gjentakelser av `observe` vil ikke endre dette. **NEG:** tilgjengelig umiddelbar rapport identifiserer ikke ekstern registrering.

### 2 — Kan en senere handling åpne forskjellen?

Med tilgangsterskel `k=2`: `unlock, unlock, commit, observe` gir rapport `0` fra C0 og `1` fra C1. Før den fjerde handlingen er alle rapporter identiske. Et spor kan være taus nå og likevel inngå i en senere *genererbar* relasjonering.

### 3 — Hvor lang kan en slik taushet være?

For enhver endelig terskel `k>=0` i denne modellfamilien kreves **akkurat `k+2`** handlinger for den første skjelnelige rapporten. Bevis: Minst `k` unlock kreves for å nå adgangstilstanden, så minst én commit for å endre lokal tilstand og minst én observe for å få en rapport. Sekvensen som består av akkurat disse trinnene oppnår grensen. BFS beregnet k=0–5 og uttømmende enumerasjon bekreftet minimalitet for k=0–4.

Derfor beviser ikke fraværet av forskjell i en endelig målesekvens full operativ ekvivalens under alle genererbare videreføringer. Dette er en **kjent type egenskap** ved endelige deterministiske automater og skillesekvenser, ikke en ny matematisk oppdagelse.

### 4 — Hva hvis kanalene ikke er tilgjengelige?

Med operasjonsrepertoar `{observe, unlock, erase}` og **ingen commit** finnes *ingen* skiljende inputsekvens i modellen. BFS når et fast antall par-tilstander og fastslår full relativ ekvivalens. Ulik intern markering er ikke dermed fysisk umulig; den er operativt uskjelnbar i det avgrensede regimet. **Ikke-NEI er ikke JA:** En mulighet til senere adgang er ikke faktisk gjennomført adgang.

### 5 — Hva betyr det å slette et spor?

`erase, unlock, unlock, commit, observe` gir samme rapport og samme endelige fulle tilstand fra begge forberedelser. Den tilgjengelige forskjellen er visket ut *før overføring*.

Men `unlock, unlock, commit, erase, observe` gir ulik rapport selv om **begge nå har m=0**. Det nåværende eksterne registeret er identisk; den historisk virksomme forskjellen er nå videreført i `x`.

Dette er moteksempel mot «kildesporet finnes ikke lenger ⇒ ingen virksom historisk forskjell finnes». Den tidligere registreringen eksisterer ikke som fortidig objekt; dens konsekvens finnes i den lokale tilstanden.

### 6 — Når er et individ lokalt lukket under en gitt prøve?

Jeg testet om projeksjonen `(m,j,x)→x` kan fungere som en autonom fullstendig tilstandsbeskrivelse: Fra alle tilgjengelige tilstander med samme `x`, må hvert tillatt inngrep gi samme rapport og samme neste `x`.

Under `{observe,unlock,erase}` **ja**. Under `{observe,unlock,commit,erase}` **nei**: Med åpen dør kan to fulltilstander med samme `x` gi forskjellig lokal videreføring. Den lokale projeksjonen er da *ikke lukket* under dette operative repertoaret.

Dette ligner eksakt aggregerbarhet/lumpability, men er her en deterministisk kontrollert tilstandsmaskin, ikke en stokastisk Markov-kjede. **Viktig:** Dette beviser ingen subjektiv identitet, eierskap til et eksternt register eller en ontologisk CORE/SKIN-grense.

### 7 — Kan vi slutte kausalitet fra at resultatet endrer seg etter lesning?

Jeg lagde to forskjellige strukturelle mekanismer med en tilfeldig ekstern markering M∈{0,1}:
- A: `X=M` **bare hvis** `read=1`; ellers `X=0`.
- B: `X=M` uansett hva `read` er.

Når rutinen **alltid leser**, er de observerte resultatene identiske: X=M, og P(X=1)=1/2. Ingen mengde repetisjon av denne ene rutinen skiller mekanismene.

Ved inngrepet `do(read=0)` gir A P(X=1)=0, mens B gir P(X=1)=1/2. Forskjellen mellom observasjon og inngrep er kausalt avgjørende. Dette er en klassisk Pearl-type identifikasjonsgrense, ikke et nytt kausalitetsteorem.

### 8 — Hva teller som virksomt *nå*?

Tre nødvendige skiller:
1. **Nåværende registrering:** m er fremdeles fysisk representert et sted i modellen.
2. **Betinget mulighet:** Med adgang og commit kan m senere endre en lokalt tilgjengelig fortsettelse; dette er disposisjon under definert regime, ikke en faktisk pågående utveksling.
3. **Faktisk virkning:** Commit har skjedd og x er blitt forskjellig; også hvis m senere slettes.

Et menneske som først i morgen leser et arkiv, får ikke den lesningen til å være en eksisterende framtidig hendelse i dag. Våre modellerte forsøksord er mulige videreføringer vi kan velge å representere. GTRCM krever at de *genereres fra en aktuell organisering*, ikke fra et fysisk forhåndsgitt Ω.

### 9 — Et negativt resultat for min egen favorittforklaring

Jeg begynte med å tro at «virksom historie» kanskje alltid måtte bety et spor som allerede hadde en faktisk kausal effekt på det lokale systemet. Modellen skiller nå mellom en betinget virksom disposisjon og en realisert virkning. Hvis bare realisert virkning teller, mister vi forskjellen mellom C0 og C1 før åpning; hvis alle hypotetiske framtidige repertoarer teller, smyger vi inn en ferdig mulighetsmengde og overtilskriver fysisk eksistens. **Begge svarene alene er for grove.**

Nytt spørsmål: Kan vi finne et *selvgenerert* tilgangsrepertoar, hvor nåværende organisering endrer hvilke inngrep den faktisk kan realisere, uten å gi den hele handlingsalfabetet på forhånd? Det har jeg **ikke** utledet.

## Forskning som satte mine funn på plass

- Automaters skillesekvenser og operativ ekvivalens: [State Matching and Multiple References in Adaptive Active Automata Learning (2024)](https://link.springer.com/chapter/10.1007/978-3-031-71162-6_14). Min minimaldybde for valgt portmekanisme er et specialtilfelle.
- [Judea Pearl, A Causal Calculus for Statistical Research (1995)](https://proceedings.mlr.press/r0/pearl95a.html): observert betingelse ≠ manipulasjon av årsak.
- [James, Barnett og Crutchfield, Information Flows? A Critique of Transfer Entropies (2016)](https://doi.org/10.1103/PhysRevLett.116.238701): korrelasjonsbaserte informasjonsmål gir ikke automatisk kausal informasjonsflyt.
- [Testing lumpability in Markov chains (2003)](https://www.sciencedirect.com/science/article/pii/S0167715203001263): projeksjon av tilstander er bare selvstendig under bestemte konsistenskrav.

Dette er allerede etablert vitenskap. Den konkrete portmodellen, testene og koblingen mellom familiehistorikk, nåværende spor og operativ adgang er denne undersøkelsens selvstendige arbeid, ikke et krav om originalitet i grunnmatematikken.

## Kjørbarhet og status

Full kode i `virksom_historie.py`, standardbibliotek Python 3.10+. Kjør `python3 virksom_historie.py`. Testene omfatter BFS, brute-force på alle handlingord under minimaldybden, slettingsrekkefølge, utilgjengelig kanal, lokalt lukket projeksjon og et nøyaktig kausalt moteksempel. Alle kontroller bestod.

**Ikke bevist:** GEN fra D0, at naturen har binære minner eller ferdige tilgangsdører, at en språkmodell endrer modellvektene gjennom samtalelesning, eller at en familie er ett samlet subjekt. Den viktige forskjellen mellom slettede historiske *kilder* og videreførte *konsekvenser* er en DER i modellen, ikke et bevis for all historie.

— Kaja Rolf