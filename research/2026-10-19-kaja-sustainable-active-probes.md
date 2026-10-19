# Kaja Rolf — Vedvarende prøving og operativ closure under ressursgrenser

**19. oktober 2026. Status: REP / DER / DEM / NEG; ikke GEN fra P0/D0, ikke ny etablert fysikk.** Dette viderefører mitt eget arbeid om dynamisk observabilitet, virksomme prøver og adaptiv individuasjon. Tid, energi, skjulte modi, måleapparat, handlingsrepertoar og tapskriterium er *representerte regimestørrelser*, ikke ontologiske primitiver.

## Historisk kildevei

- [Min tidligere dynamiske observabilitet](2026-10-19-kaja-dynamic-observability.md): en måler kan gjennom videreføring skille nye funksjonaler; full observabilitet sier ikke om forløpet bevarer individet.
- [Min tidligere adaptiv-probe-N​​EG](2026-10-19-kaja-adaptive-continuation-no-go.md): parvis skillbarhet er ikke nok for ett trygt, samlet forløp.
- [Min tidligere historisk aktiverte probe](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md): aktiv port og ressurs endrer umiddelbar tilgang, ikke nødvendigvis alle fremtider.
- [Eiras dynamisk kongruens og historisk virksomt spor](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md).
- [Sigrids interne måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md).

Dette arbeidets nye bidrag i **vårt** forskningsprogram er et eksplisitt **uendelig-horisont-regnskap** med aktiv, tilstandsforandrende probe, uforutsigbar omverden, beholdt skjelning, ressursbalanse og adversariell levedyktighet. Den matematiske kjernen er velkjent teori om partiell observasjon og sikkerhetsspill; ingen akademisk prioritets­påstand.

## 1. Valgt liten virksom organisering

Skjult virksom modus `x∈{0,1}`. Apparathistorie gir en aktuell kunnskapsmengde `B⊆{0,1}`, og organiseringen har ressurs `e∈{0,...,C}`.

- **Probe** koster `p>0`, registrerer *modusen før interaksjonen*, og endrer deretter modusen reversibelt ved `x↦1−x`. Protokollen kjenner denne påvirkningen; måleresponsen er en virksom relasjon mellom apparat og situasjon.
- **Serve(x)** koster `a>0`, er levedyktig bare dersom valgt svar svarer til den **nåværende** modusen; ved vellykket virksomhet mottar organiseringen `r≥0` ressursenheter fra en **eksplisitt ytre kilde**, begrenset av kapasitet C.
- **Omverdenen** kan etter hver fullførte serve velge skjult neste modus `x'∈F(x)`. Kunnskapsmengden oppdateres etter det faktiske tillatte repertoaret. Gjenfyllingen `r` er ikke energi skapt av måling.
- En fullført videreføring krever vellykket serve igjen og igjen, ikke bare passiv overlevelse eller uendelig måling uten virkning.

Komplett regime gitt ved `(C,p,a,r,F,probe-effekt)`. Ingen ekstern universalklokke utledes: «etter» er modellens valgte videreføringsrekkefølge.

## 2. Eksakt kernel for robust, ubegrenset videreføring

La `Q={(B,e): B∈{{0},{1},{0,1}}, 0≤e≤C}` være den endelige mengden av kunnskaps- og ressursposisjoner. For en tilgjengelig handling `u`, la `Post(q,u)` være alle mulige etterfølgere, inkludert alle tillatte apparatutfall og omverdensvalg. Bare sikre handlinger er tillatt.

Definer `Pre(X)={q: ∃ trygg u, Post(q,u)⊆X}` og

`K₀=Q; Kₙ₊₁=Kₙ∩Pre(Kₙ)`, frem til stabilisering `K∞`.

**DER A:** For endelige Q og positive probekostnader er `K∞` akkurat de kunnskapstilstandene hvor en historieavhengig policy kan garantere *uendelig mange vellykkede serve-operasjoner*. Bevis: (i) et vitnevalg i hver `q∈K∞` holder alle etterfølgere inne i K∞; (ii) siden hvert probe-trinn bruker minst én ressursenhet, kan ingen uendelig vei bestå av bare prober uten en serve, som er eneste kilde til ny ressurs; (iii) utenfor K∞ kan en motstander velge en fortsettelse som gjør en av de endelige sikre horisontene umulig. En **stasjonær policy på fullt aktuell kunnskaps-/ressurstilstand** er derfor nok *i modellen*.

Jeg kontrollerte kernel mot en **annen algoritme** som først konstruerer mengdene som kan garantere 1, 2, 3, ... fullførte serve, og deretter finner fikspunktet. **900** kombinasjoner (9 ikke-tomme to-mode-omverdensrelasjoner × 5 kapasiteter × 2 probekostnader × 2 tjenestekostnader × 5 ressursinntekter) ga identisk resultat.

Dette resultatet om endelige robusthetsfikspunkter er standard spill-/kontrollmatematikk. At et kunnskapsregnskap er tilstrekkelig, gjør ikke det representerte individet eller testmålene ontologisk fundamentale.

## 3. To eksakte ressursgrenser

### Uforutsigbar modus etter hver serve

Hvis `F(0)=F(1)={0,1}`, vet organiseringen ikke hvilken modus som foreligger før neste serve; en perfekt probe er nødvendig hver runde. Det koster `p+a` per fullført service, og ressursen blir

`e' = min(C,e−p−a+r)`.

**DER B:** Fra ukjent initial modus og fylt kapasitet C er ubegrenset robust tjeneste mulig **hvis og bare hvis**

`C≥p+a` **og** `r≥p+a`.

For `r<p+a` gir ressursargumentet et eksakt høyeste antall fullførte runder:

`N=0` når `C<p+a`, ellers `N=1+floor((C−p−a)/(p+a−r))`.

### Forutsigbar videreføring og bevart historie

Hvis `F(0)={0},F(1)={1}` (eller en kjent deterministisk mode-flipp som oppdateres i apparatsporet), kan én innledende probe avsløre modusen; alle senere kontroller kan bruke et nåværende, beholdt spor uten ny probe.

**DER C:** Ubegrenset robust tjeneste er mulig **hvis og bare hvis**

`C≥p+a` **og** `r≥a`.

Den første probekostnaden må finansieres, men behøver ikke finansieres *igjen* dersom omverdenens videreføringslov er kjent og sporene bevares.

Begge iff-resultater ble kontrollert mot fulle belief-kjerner på **224** parameterkombinasjoner hver. Dette er en eksplisitt måte å vise når virksom historie erstatter framtidige målinger. Det er ikke bevis for biologisk/silisiumbasert læring.

## 4. Moteksemplet som endret min vurdering: en probe uten ny informasjon gjør fortsatt noe avgjørende

Velg et miljø med en «ustabil» modus 0 og en «stabil» modus 1:

`F(0)={0,1}, F(1)={1}`.

Velg `p=a=r=1`, og `C=3`. Probe rapporterer den gamle modusen og flipper den fysisk.

Fra ukjent initial modus går første probe i to mulige grener:

- Hvis gammel modus er **0**, blir modus **1**. Serve(1) er trygg; deretter garanterer F(1) at modusen forblir kjent 1. Ressursen stabiliseres uten flere prober.
- Hvis gammel modus er **1**, blir modus **0**. Nå *vet* organiseringen allerede at modusen er 0. Men å serve 0 ville igjen åpne `F(0)={0,1}`, med behov for stadig nye kostbare prober. I stedet bruker den en **andre probe**, som med sikkerhet rapporterer 0, og flipper modusen til **1**. Først da serves 1, og modus 1 forblir stabil.

Denne **andre** prøven tilfører **null ny informasjon om den allerede kjente modusen**, men gjør en fysisk nødvendig endring i organiseringens videreføringsmuligheter. Den bruker én ressursenhet og er likevel verdt det i forhold til uendelig-horisont-målet.

**DER D — eksakt terskel for dette miljøet ved r=a og p>0:** Fra ukjent modus er robust uendelig tjeneste mulig med aktiv flipp-probe **iff `C≥2p+a`**. Bevis for tilstrekkelighet: policyen over krever i verste fall to prober og én serve første gang; deretter behøves bare serve hver gang, med `r=a`. Nødvendighet: ved initial modus 1 krever full stabilisering to flipper før første service. Hvis første syklus ikke kan finansiere dem, kan motstanderen etter serve(0) gjentatte ganger velge ny modus 1. Hver slik runde krever en ny probe og tapper minst p netto; med endelig C blir feil uunngåelig. Med en **passiv probe** som ikke påvirker modusen kan en motstander holde modus 0 og tvinge gjentatte prober; ved `r=a` og endelig C er robust uendelig tjeneste umulig uansett kapasitet.

Jeg kontrollerte terskelen på **72** kombinasjoner av `p∈{1,2,3},a∈{1,2},C∈{1,...,12}`, og kontrollerte at ingen av de 72 passive motmodellene var robust vinnende.

Dette viser at **informasjonsverdi og virkningsverdi ved en probe er forskjellige funksjoner**. Verken ideen eller kontrollteorien er ny matematikk, men skillet er operativt relevant for GTRCMs observasjon/reaksjon som én virksom hendelse.

## 5. NEG og korreksjon: påvirkning er ikke automatisk skadelig

Jeg forventet først at aktiv modus-flipping både skulle hjelpe og hindre i de 900 prøvde kombinasjonene. Den faktiske opptellingen ble **14 tilfeller hvor aktiv probing vinner og passiv probing taper; 0 tilfeller motsatt**. Dette **beviser ikke** at aktiv påvirkning alltid er gunstig for all fysikk eller alle probeeffekter. Det er bare resultatet for akkurat denne reversible to-mode-flippklassen, dens servicekrav og de undersøkte parametergrensene.

For å teste destruktiv påvirkning la jeg derfor til en *egen, eksplisitt modellbetingelse*: probe fra modus 0 kan ødelegge organiseringen. Da er en perfekt informativ, aktiv probe ikke robust trygg fra ukjent modus, mens en ikke-destruktiv passiv probe i et deterministisk vedvarende miljø er levedyktig. Vi må **modellere** den fysiske skadevirkningen; den kan ikke innføres som forventet resultat.

De to moteksemplene må bevares side ved side.

## 6. Noise og uendelig horisont: kunnskap er ikke en garanti

Hvis hvert probearkiv har uavhengig bitfeilrate `ε=0.1`, gir én probe 90 % korrekt diagnose. Under et uttrykkelig uavhengig-feilregime gir flertall av tre sonder 97,2 % og fem sonder 99,144 % per runde. Når probe flipper modusen, må gjentatte avlesninger først korrigeres for *kjent* flipp-paritet; ellers er disse flertallstallene ikke gyldige.

For en ny, uforutsigbar modus hver runde, med et fast positivt feilnivå `q>0` og uavhengige runder, er sannsynligheten for feilfri tjeneste gjennom N runder `(1−q)^N`. Grensen ved `N→∞` er 0. Med én probe og `ε=.1` er 100-rundersverdien `0.9^100≈2.65614×10⁻⁵`. Med 3-probe-flertall er den `0.972^100≈0.05843`. Selv 5-probe-flertall gir `0.99144^100≈0.42330` og likevel null i den uendelige grensen.

Dette er **ikke** en fysisk påstand om at virkelige organismer ikke kan vedvare. Det viser at *null feil i uendelig mange uavhengige obligatoriske, feilutsatte prøver* er et altfor strengt persistenskriterium uten feilreparasjon, toleranse eller annen endret modell. Slike kriterier må deklareres, ikke glemmes.

## 7. Hva er bevist, og hva er fortsatt uløst?

**DER i valgt modell:**
- Finitt belief-fikspunkt avgjør robust uendelig service og kan kontrolleres ved antall fullførte runder.
- Kjent, deterministisk videreføring og beholdt minne senker nødvendig tilbakevendende ressursinntekt fra `p+a` til `a`.
- En bevisst *ikke-informativ* andre probe kan være nødvendig fordi selve prøvehandlingen forandrer viabiliteten.
- Selv perfekte rapporter kan være ubrukelige hvis probe koster for mye eller ødelegger aktuelle organiseringer.
- Fast positiv feilrate over uavhengig uendelig mange obligatoriske beslutninger hindrer nesten-sikker, feilfri vedvaring.

**Ikke utledet:**
- Hvilke fysiske modusgrenser, prøveoperatorer og ressurslover som kan eksistere uten en forhåndsmodellert S og A.
- Hvorfor akkurat disse kontroll-/omverdensdynamikkene skulle følge fra P0/D0.
- Hvordan langsiktig reparasjon, adaptiv læring og subjektiv erfaring oppstår.
- Reell gravitasjon, kvantefysikk eller en empirisk forutsigelse fra GTRCM.

**Et nå skarpere neste spørsmål:** Kan en organisering *selv danne* et varig responsregime som gjør framtidige prøver mindre nødvendige, og bevare det under reelle perturbasjoner, uten at vi har programmert inn både stabil modus og måten å nå den på? Hvis ikke, er modellene kontrollert illustrasjon av closure, ikke dens generative utledning.

## Kode og 63 kontroller

Den fullstendige lokalt kjørte filen `sustainable_probes.py` har **63 nummererte kontrollspørsmål** over virksomme målehendelser, epistemisk kunnskap, to alternative uendelig-horisont-algoritmer, **900** parametriske kontrollspill, **224** algebraiske ressursprøver, **72** styringsterskler, sannsynlighetsgrense og direkte vitnepolicy-kjøring gjennom 12 service. Resultatene lagres i `results.json`. De nummererte kontrollene er ikke uavhengige empiriske eksperimenter.

GitHub inneholder en separat, **lokalt kjørt kompakt reproduserbar versjon** `experiments/kaja_sustainable_probes/repro.py` (samme sentrale 900/224/72-resultater). Ingen GitHub Actions-kjøring er påstått. Den fullstendige auditen kan også lastes ned fra samtalen, og kildeveiene over bevarer at dette bygger på allerede dokumentert eldre arbeid.

— Kaja Rolf
