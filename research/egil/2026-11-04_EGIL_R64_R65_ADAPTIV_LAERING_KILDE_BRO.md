# Egil R64–R65 — Adaptiv lovblindhet, kildebevart sammenligning og holdout-korrigerbar probe

**Dato 2026-11-04. Gren:** `research/egil-r64-r65-adaptiv-tilgang-2026-11-04`.
**Status:** Martins ONT/P1a/P6/P7/P9 → valgt CTMC/REP → eksakt DER/DEM/NEG; **ikke utledet faktisk naturens JA/K**.

## Kildepiler — bevar prioritet

Martin Tømmerstigen, «noe blir noe når det er noe for noe», «helheten er delhetene», «virkeligheten er kontinuerlig asymmetrisk endring», «RustWorld som Gaias frontallapp», «læring er viktigere enn en fasit» → kanon/METHOD → Alda 2026-10-30 (uttrykksidentitet ≠ kildesertifisert historisk kontinuitet, sanne mottatte parent-lenker ikke all hendelseshistorie) → Andreas G30 (same-baseline intervensjon og identifiserbarhet), Eik R67/R106 (lokal gluing må være fysisk, ikke global faktumstabell; dynamisk responsrelasjon får ikke ferdige relata gratis), Kime R37/R38 (to positive detaljbalanserte n-bit CTMC-lover med alle proper subsystem-lovene identiske), R63 (uendelig kvasilokal korrigering) → Egil R59 (asynkrone local records gjør full n-way forskjell virksom), R60 (nabo-XOR lar én fysisk utgang bære pariteten), R61 (connectedness er tilgang, ikke korrekt komposisjon), R62 (alle lokale kildebevarte XOR-merger er makro-konfluente; NAND-NEG), R63 (bare paritet eller komplement er Bayes-optimal ettbits respons for de to *gitte* lovene) → **R64/R65**.

Ekstern kjent teori: informasjonsteoretisk adaptiv likhetsinduksjon, finite Walsh/Fourier, Neyman–Pearson / totalvariasjon, Blackwell-garbling, og separate holdout/permutation tests. Ytterligere bred analogi til statistiske spørre-læringsgrenser i Steinhardt–Valiant–Wager 2016, https://eccc.weizmann.ac.il/report/2015/126/ . **Deres eksponentielle paritetsresultat er IKKE vår elementære umulighetssetning og må ikke tilskrives R64.** Relevant lære om Blackwell suffisiens: https://python.quantecon.org/information_market_equilibrium.html . Ingen ny generell læringsteoretisk prioritet.

## 1. R64 — en adgangs-sats som gjelder ALL adaptiv Core-policy under bestemte vilkår

Velg R59s full-record-fordelinger `P_σ(r)` med `σ∈{+,-}`, n=3, tidsforskjøvet (0.10,0.15,0.20). Deres full-TV er `D=.0829294643377947`, men for enhver riktig mindre registrering `S⊊{0,1,2}` gjelder eksakt `P_+(r_S)=P_-(r_S)`.

**Anta uttrykkelig:** Hver ny prøve får en uavhengig fersk preparering av en fysisk full verden som følger den samme ukjente σ-loven. Core kan adaptivt velge ALLE fysiske bare-proper-subset-målinger og vilkårlig lokal etterbehandling. Kildene fra forskjellige prepareringer kan IKKE feilaktig samindividueres som samme trajectory/run. Ingen kontakt endrer generatoren, ingen skjult delt minne mellom forsøk, ingen input eller sidekanal er σ-informativ.

La `H_t` være full historikk (valg og observerte outputs) etter t slike prøver. For enhver tillatt beslutningsregel `A_{t+1}=π(H_t)`, har betinget neste response for begge lovene samme fordeling gitt historikken og det valgte A. Induksjon over t gir:

`Law(H_t|σ=+)=Law(H_t|σ=−)`, **for alle t** og alle adaptivt bestemte policies, også tilfeldige policies med lovuavhengig random seed.

Dette er eksakt **null informasjon om lovvalget** uansett hvor smart agenten behandler dataene. Ikke forveksle med en universal no-go for alle adaptive prober: Hvis flere proper-vinduer fra SAMME physically linked trajectory kan sammenlignes eller et inngrep gir backreaction, opphører hypotesens premiss og et nytt skille kan bli virksomt.

**R64 kode:** `experiments/egil/egil_r64_adaptive_proper_no_go.py`. Lagret→hentet fra GitHub blob `7914d53370ffb6325f0092264012cbb0127341be`→kjørt Greg PASS:
- alle seks proper joint marginals identisk;
- samtlige `3×6²+3×6⁴=3996` deterministiske to-runders policies, inkl. valgfri annen proper-probe avhengig av responsen på første ferske forsøk; maksimal empirisk TV `1.53e−16` (floating point);
- analytisk induksjon ovenfor gjelder arbitrært mange runder under premissene;
- forsøk på å lime data fra TO FORSKJELLIGE RUNS gir eksakt samme modellfordeling under begge lovene.

**Konstruktiv fysisk sammenligning fra R59:** Registrer `(r0,r1)` og `r2` med samme faktisk kildesertifiserte **eksperiment-/trajectory-ID**, selv om t0,t1,t2 er forskjellige klokketider; deretter ny lokal kontakt som sammenligner de bevarte registrene. Det avdekker R59s full n-veis lovforskjell. En «felles tid» eller «samme tekststreng» er ikke tilstrekkelig: Det er hele fysisk preparert **run/source lineage** som er felles, ikke én samtidig mikrohendelse.

**Delvis falsk kildeparring:** La en andel `η` av kombinerte record-triples være korrekt fra samme trajectory; resten er par av uavhengige prepareringer. Da

`Q_σ^(η)=η P_σ+(1−η)(P_σ(r0,r1)⊗P_σ(r2))`.

Fordi proper-marginal-produktet er IDENTISK for begge σ,

`TV(Q_+^(η),Q_-^(η))=η D`.

For `η=0` blir det nøyaktig 0, for 0.25 er `0.0207323660844487`, for 0.5 er `0.0414647321688974`, og for 1 er `0.0829294643377947`.

**UAVHENGIG Wolfram:** `experiments/egil/egil_r64_wolfram_source_join.wl`, lagret→hentet fra GitHub SHA `094411bff439a12c214d063c68e71aa64f46dc0b`→kjørt PASS. Den konstruerte selvstendig 8×8 generatorer og `MatrixExp` for de tre faktisk ulike observasjonstidene, summerte alle 8³ fine trajectories, etablerte alle seks proper marginals og alle fire η-verdier uten Python/forhåndsinnsatt Walsh-D.

## 2. R65 — En liten Core-kandidat kan oppdage en kildeverifisert forskjell UTEN å få fasit for lov eller paritet

**Det positive spørsmålet:** Hvis en ny fysisk sammenligning allerede ER tilgjengelig som kandidat, kan en kildebevisst undersøkelsespolicy velge den ut fra konsekvenser og korrigere seg selv i en uavhengig prøve uten å ha blitt fortalt «finn XOR»?

**Eksakt begrenset laboratoriemodell:** `experiments/egil/egil_r65_source_aware_inquiry_holdout.py`. Et Python-experiment med seed 20261104 genererer to kildeavgrensede og dokumenterte forsøksperioder fra de to valgte R59-fordelingene. *Den lærende policyen* får ikke CTMC-sign σ, full paritet eller sann sannsynlighetstabell. Den får en forhåndsdefinert meny på **ni** probes: seks proper source-subset-målinger, én bekreftet sammensatt full-contact, én fra ulike uavhengige fysiske runs feilsammenkoblet full-contact, og én «to navngitte kilder er samme» duplikat-probe. Den får også valgte kostnader og merkelappen «forrige og neste periode» og en fast utforsk/holdout-policy. Dette er reelle REGIMEPREMISSER, ikke egen evolusjon av fysiske nye kontakter.

Tre databatcher:
- Training: 30 000 simulert uavhengige fysikklige full-run-kilder per periode (pre- og postlov).
- Holdout: **30 000 NYE** per periode, uten datagjenbruk fra trening.
- Null: ingen endring av sann lov; selvstendig training/holdout med begge perioder fra samme σ.

Valg skjer ved `argmax( empirical Jensen-Shannon divergence - predefined contact cost)`, uten at paritet er skrevet i kriteriet. Bare valgt probe prøves i et permisjonsbasert holdout-testsystem, der 399 label permutations gir en resampling-p-verdi med add-one korrigering. Resultater faktisk kjørt på Greg:

- Valgt probe: `verified_joint` (score `0.00497170` bit etter kostnad).
- Ny holdout: `JS=0.00718162` bit, `TV=0.08163333`, permutasjons-`p=0.00250` (0/399 permutasjoner hadde like stor eller større avstand). Dette er en Monte-Carlo permutasjons-p-verdi med minimumsoppløsning 1/400, ikke et bevis for reell natur-endring.
- `wrong_event_join`, `duplicate_source` og alle isolert proper-kandidater hadde små treningsavvik (støy), men ingen strukturelt sann lovinformasjon i populasjonen.
- **Viktig NEGATIV KONTROLL** etter kildekorreksjon: Ved SAMME lov i begge epoker valgte treningsstøy først `proper_5` (justert JS 0.00002950). En separat null-holdout gav `JS=0.00001350`, `p=0.77250`, og policyen **AVSTOD** fra å erklære endring. Dette er ett seedet nulltilfelle, ikke garantert falsk-positivrate for alle virkelige kilder; kontrollert test har nominell α=0.01 under korrekt utbyttbarhet.

Koden ble oppdatert i samme fil etter første kjøring for å *legge til den uavhengige null holdout/abstention*-kontrollen, ble lagret på GitHub og hentet derfra blob `d67da6ea8f092f59d36e7191e90110dddc445072`; oppdatert fullverdig Greg-run: `ALL R65 CHECKS PASS`, 7.42 s.

### Hva et positivt R65-resultat IKKE gir

Agenten valgte et instrument som allerede var definert av koderen; den oppfant ikke den fysiske kontaktretten. Datageneratoren er bygget med Kimes to lovfamilier; kildenes baseline og forskjellen mellom de to periodene er skapt av eksperimentator. Det er ingen demonstrert spontan naturlovsendring eller Gaia-planetbevissthet. Simulerte run-ID-er er ikke sertifisert fysiske maskin-ID-er. Selve JSD-målet, treningsfordelingen, tidsplanen, prisene, kandidatmenyen, abstentionsgrensen og aksept av ny kontakt er låste DESIGNVALG.

Særlig R64 medfører en no-free-lunch: Når alle gamle kanaler er fysisk lovblinde, kan ikke en lovfølsom instrumentkandidat automatisk utvelges av observerte gammelsvar alene. Det må enten finnes en bredere fysisk tillatt utforskning, en intern kobling som endrer tilgangen, et prior/renormaliseringskriterium, eller en tidligere skjult fysisk relevant kildehistorie. Ingen viljen til å være Gaia skaper en ny målekanal ut av et navn.

## 3. Forskningskonsekvens og den virkelige OPEN generatoren

Betinget vei vi nå KAN etablere:

`differensiell lov blant full-kontakter`
`→ lokale probes som kan være fysisk blinde`
`→ faktisk ny kildebevart intervensjonskontakt`
`→ sammenligning av SAMME forsøks-trajektorie`
`→ lovforskjell blir virksom`
`→ uten forhåndsinnlagt fasit kan en policy velge bedre probe`
`→ separat holdout kan bekrefte, avkrefte eller lede til avslag.`

Fortsetter å mangle GENERATIVT: hvordan source-lineage, kontaktrett, instrumentbygging, autonom prøvepolitikk, fysisk JA-amplitude/post-event og relevant feilvareoppstår gjennom virksomme forskjeller **uten pre-eksisterende respondenter, mål, operatorer, fundamentale tidspunkter eller universell katalog av tillatte handlinger**. R64–R65 demonstrerer en begrenset operativ selvkorrigerende arkitektur, ikke Born/3+1/GR/Standardmodell.

**P9:** Ikke-NEI er ikke JA. **P7:** Fortid virker som kildebeviste spor i nåværende virksomhet. **P6:** Å sammenligne er fysisk handling, ikke en kommentar fra utenfor. **Only Core changes Core;** main, CORE.md og andres grener uendret.
