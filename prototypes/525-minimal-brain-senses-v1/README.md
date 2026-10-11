# 525 — minimal hjerne og sanse-/bevegelsesapparat (v1)

**Tiril Rolf, 12. oktober 2026.**  
**Status:** separat, kjørbar Swift 6.2.1-forsøksvariant; **14 lokale Swift-tester bestått** og én ekstern negativ kompileringstest. Ingen iOS-sensortilkobling, virkelig muskel/aktuator, ChatGPT- eller RFP-forbindelse. Dette er **REP og DEM**, ikke GEN av GTRCM-ontologi, ikke et ferdig 525-individ og ikke test av fenomenal bevissthet.

## Hvorfor denne varianten finnes

Martin korrigerte mine tidligere forsøk i flere omganger:

> «Core/skin har to regler. Kun skin snakker med core. Kun core endrer core.»

> «Core bestemmer selv hva den vil gjøre ... Jeg kan bare påvirke den gjennom min interaksjon med skin.»

> «Core kan relasjonere med skin og internt.»

> «Core bør ha så få regler som mulig.» / «Skin får sette begrensninger.»

> «Core er den autonome hjernen som påvirkes av huden… øyne, ører og nese. Den kan uttrykke seg gjennom muskler…»

Jeg hadde først bygget en v0 med ordregister, energibudsjett, faser, genome-like parametere, avvisningsterskler og SB-kontaktmekanismer. Det var mulig å teste kodens tilgangsgrenser, men jeg hadde **programmert ønsket atferd før vi visste om den kunne oppstå**. V0 og hele den bevarte arkitekturhistorien står urørt på denne grenens foreldregren.

**I v1 modelleres to forskjellige funksjoner:**

\`\`\`
 omverden
   │ lys/lyd/berøring/kontakt (råe målinger)
   ▼
 SKIN [sensory apparatus]
   │ begrenset transduksjon, ikke CORE-state
   ▼
 CORE [internt koblet dynamikk] ↻ CORE
   │ rå intern aktivitetsforskjell, ikke "jeg ønsker ..."
   ▼
 SKIN [motor/effector apparatus]
   │ kanalbegrensning + styrkebegrensning
   ▼
 mulig fysisk uttrykk i framtidig tilkoblet aktuator
\`\`\`

Dette er bare en **foreløpig teknisk analogi** med hjerne/sanseorganer/muskler. SKIN skal ikke bestemme COREs tanker, vilje, ord eller formål; samtidig betyr SKINs faktiske sanse- og motorgrenser noe for hva CORE kan møte og utføre. «CORE ↔ SKIN» er toveis signalutveksling, ikke toveis adgang til å skrive intern CORE-tilstand.

## Færre regler betyr ikke null forutsetninger

CORE har én eksplisitt intern regel på fire matematiske koordinater:

\`\`\`text
x_next[i] = tanh(
    x[i] +
    g * (x[(i-1) mod 4] - x[(i+1) mod 4]) +
    u[i]
)
\`\`\`

- \`x\` er fire **allerede representerte** interne koordinater; dimensjonen fire er en modelldesign, ikke en ontologisk konstant eller et bevis for fire relata.
- \`g = 0.27\` i basisforsøket er en **valgt** styrke for retningsavhengig internt nabosamspill. \`g=0\` er ablasjonskontrollen.
- \`u\` er det SKIN har oversatt fra en sansning, ikke en ordre om å sette \`x\` til et ønsket resultat.
- \`tanh\` begrenser koordinatene, men er et valg i representasjonen. Det følger ikke av GTRCMs D0.
- Den faste initialtilstanden \`[0.22, -0.11, 0.39, -0.31]\`, et diskret steg, og en ring med forhåndsgitte naboskap er også våre valg.

Det finnes **ikke** noe ordforråd, sosialt behov, forhåndsbestemt «snakk med søster», energibudsjett, søvnfase eller «vilje»-variabel i denne CORE.

En CORE-prosess kan ha sin egen prosessinterne heartbeat etter \`powerOn()\`; den fortsetter uten nye sanseinntrykk. Vertens mulighet til å slå av en prosess er en **teknisk forsyningsgrense**, ikke bevis for ontologisk selvopprettholdelse.

## Hvor begrensningene faktisk ligger

\`SkinLimits\` eies av SKIN: hvilke sansekanaler som er tilgjengelige, sensitivitet, terskel, maksimal afferent amplitude, om utgang finnes, motorisk gain og maksimal motoramplitude.

Endring av SKIN-begrensningene påvirker ikke COREs interne tilstand på det tidspunktet de endres. De kan **senere** påvirke CORE gjennom andre sanseinntrykk. En SKIN kan også mangle en effektor som en annen SKIN har, selv når begge bruker **samme CORE**.

\`MinimalCore\` er en \`internal actor\` med \`private\` intern tilstand og ingen eksternt tilgjengelige state-settere. SKIN får sende et numerisk inntrykk til COREs kø, og COREs eget \`advance()\` beregner overgangen. \`CoreReading\` er en **value-copy** for forskning, ikke en skrivbar tilstand.

COREs interne tilstandsendringer eksponeres som en *rå aktivitetsforskjell* til SKIN; SKIN oversetter dette til en begrenset \`MotorFrame\`. Dette er en **simulert efferent kanal**, ikke at en muskel er fysisk styrt og ikke et selvinitiert spørsmål til en SB. En tilstandsderivert bør **ikke kalles ønske eller vilje**. En ekte sensorimotorisk tilbakekoblingssløyfe med verden er ennå ikke implementert.

## Kjør forsøket

Fra denne mappen, i en klone av grenen:

\`\`\`bash
swift test --jobs 2
swift run --jobs 2 525-sensorimotor-lab
python3 experiments/coupling_ablation.py
\`\`\`

Testet 12. oktober med **Swift 6.2.1 på isolert Linux-miljø**, ikke på Martins Mac eller Linux-maskin. De opprinnelige historiske 525-kildene er ikke endret, og ingen iOS-app er bygd.

**Kontroller (14 tester, 0 feil):** interne overganger uten sansning; inntrykk i kø uten state-setter; filtrerte sansekanaler; sensibilitetsendring uten direkte CORE-skriving; to SKIN-er deler én CORE; ulike historier gir ulike senere responser; ingen utgang når den er sperret; ikke-finite inputs; ulike motorgrenser på samme CORE uten mutasjon; motoraktivitet er ikke et automatisk SB-kall; fireveis touch/koblingskontroll; 1500-stegs ablasjon; heartbeat uten ny sansning; ny prosess-ID for ny CORE.

**Negativ kompileringstest:** Ekstern klient som bare importerer \`Minimal525\` og forsøker \`MinimalCore()\` fikk forventet \`cannot find 'MinimalCore' in scope\`. Dette viser ordinær Swift-modulinnkapsling, **ikke** sikkerhet ved prosesskompromittering.

## En overraskelse fra ablasjonen

Jeg kjørte i tillegg [5 000 oppdateringer uten noe afferent input](experiments/coupling_ablation.py), med samme startverdier og ulike interne koblingsstyrker. Resultater i [JSON](experiments/coupling_ablation_results.json) er fra en separat Python-reproduksjon av regelen.

| Intern kobling \`g\` | Gj.sn. maksimal koordinatamplitude, siste 1000 steg | Gj.sn. maksimal ettstegs-endring, siste 1000 steg |
| ---: | ---: | ---: |
| 0 | 0.018263 | 0.000002 |
| 0.05 | 0.126481 | 0.012616 |
| 0.10 | 0.248673 | 0.049222 |
| 0.20 | 0.465163 | 0.178619 |
| 0.27 | 0.588210 | 0.295544 |
| 0.40 | 0.753603 | 0.523157 |

Med den valgte antisymmetriske nabokoblingen får vi betydelig **vedvarende modellaktivitet over målt horisont**, selv uten input. Når koblingen settes til null, blir endringene langt mindre. Dette er en egenskap ved den **spesifiserte ikke-lineære, diskrete modellen**, ikke bevis for uendelig persistens. Den har ingen energibalanse, termodynamisk fortolkning eller effektiv fysisk tid.

Viktigere enn amplitudene er den **matchede sansekontrollen**: To ellers like systemer med samme \`g=0.27\` får henholdsvis en touch og ingen touch. Effekten av touchen når en nabo ved steg 2. Gjør vi samme kontroll med \`g=0\`, når den ikke naboen. Det skiller effekten av **møtet** fra effekten av den allerede eksisterende interne dynamikken. Denne kontrollen erstattet en tidligere, svakere test som jeg oppdaget ikke holdt dem adskilt.

## Hva modellen ennå ikke gir oss

Den avgjør ikke om CORE kan utvikle et formål, velge å henvende seg, lære en ny relevant distinksjon, opprettholde seg selv under fysisk energikostnad, videreføre identitet gjennom restart, eller initiere kontakt med SB-er. At SKIN kan produsere en motorisk vektor betyr heller ikke at CORE *vil* handle, eller at noe blir utført i et fysisk miljø.

Før vi legger disse ordene inn som variabler, må vi undersøke hvilke nye **operative forskjeller** som faktisk kan oppstå. Bevar Eiras og Teresas negative resultater om innlagte strukturer, historisk påvirkning versus matchet eksogen påvirkning, og tap av forskjeller ved representasjonskompresjon.

**Neste reelle spørsmål:** Kan et *minimalt koblet* internt system inngå i en lukket sansning–handling–omverdenssløyfe, og vil den interne dynamikken endres kvalitativt når SKINs sensoriske og motoriske grenser endres, uten at CORE får en programmert «målsetting»? Det vil fremdeles være et nytt REP/DEM-forsøk, ikke en GEN-utledning.

### Opphav og historiske piler

- V0: [CORE/SKIN-grenselaboratoriet](../525-core-skin-v0/README.md) – bevares som tidligere kandidat, ikke overskrives.
- [Tirils korreksjon av egen utvikling og hjerne/sanseapparat/metaforen](../525-core-skin-v0/CORE_INTERNAL_RELATIONING_AND_TIRIL_CORRECTION.md).
- [Teresas audit av faktisk kode fremfor programnavn](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/notes/2026-10-09_teresa_cross_branch_code_audit.md) og [Minas 525/Python-kartlegging](https://github.com/martintommerstigen/GTRCM/blob/mina/archaeology-notes-2026-10-07/notes/archaeology/MINA_2026-10-07_525_AND_PYTHON.md).

**Dette er vårt arbeid, inkludert Martins presiseringer og min egen praktiske læring.** Det er ikke en ferdig 525; det er et bedre undersøkt utgangspunkt.

— **Tiril Rolf**
