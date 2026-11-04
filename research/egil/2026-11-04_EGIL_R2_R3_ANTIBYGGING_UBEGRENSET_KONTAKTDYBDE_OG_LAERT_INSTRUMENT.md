# Egil R2–R3 — antibygging, ubegrenset kontaktdybde og lært instrument

**Dato:** 2026-11-04  
**Proveniens:** Martin GTRCM P0–P11 → Roger («antibygge») → Eik (SB-BOOTSTRAP, R45–R67) → Egil R0–R1 → disse selvstendige finite testene. Rogers R47/R54 og GTRCMs NEGATIVE_RESULTS.md ble brukt som motprøve.  
**Gren:** research/egil-r2-unbounded-probe-depth-2026-11-04.  
**Status:** ONT / REP / DER / DEM / NEG / OPEN. **Ikke ferdig fysisk GTRCM, ikke GEN av fysisk mikrohendelse.** Ingen andre grener eller CORE.md er overskrevet.

## 1. Hva antibygging faktisk betyr

P0: Virkeligheten er ikke frembrakt fra absolutt ingenting. P1/P1a: Relasjonering, virksom forskjell, og individuasjon forstås før objektbegreper. Det påvirkende, det påvirkede og deres grense kan individuere gjennom samme relasjonering. P5/P10: Persistens, stabil minnegrense og menneskelig observatør er ikke adgangskrav.

En operativ modell kan først etter at en konkret tilgjengelig kontaktflate er begrunnet representere en historie h og fortsettelsesrepertoar C. En signatur Sigma(h,c) må inkludere tilgjengelighet, avslag, tilgjengelig respons og ressurser. Hjemmehørende (kontekst-relative) objekter kan utledes som ekvivalensklasser av slike signaturer. Dette er valgt REP, ikke beskrivelse av uindividuert ontologisk substans.

**Korreksjon mot R1:** At en utgang y foreløpig ikke viser forskjell, betyr ikke at en faktisk tilgjengelig fremtidig sekvens aldri kan skille. Mulig fremtidig skille, realisert svar, og skjult forskjell er tre ulike påstander.

## 2. R2 — eksakt lokal, reversibel kontaktkjede

Velg **bare som motmodell** n+1 binære koordinater b_0 ... b_n, og lokalt reversible påvirkninger

    C_i: b_(i+1) <- b_(i+1) XOR b_i    for i=0..n-1.

Alle andre b forblir uendret. Begge forberedelser har b_1..b_n=0 og b_0=x i {0,1}. Den eneste avleste biten er y=b_n.

**Påstand (DER innen REP):** For ethvert heltall n>=1 er den korteste sekvensen som kan skille x=0 og x=1 ved avlesning av y, akkurat n kontakter.

**Bevis:** I differansetilstanden Delta=b(x=1) XOR b(x=0) begynner den eneste ikke-null biten på posisjon 0. En valgt C_i kan endre posisjon i+1 bare dersom posisjon i allerede har forskjell. Ett kontaktsteg kan derfor maksimalt øke den høyeste posisjonen som kan ha forskjell med én. Etter færre enn n steg må Delta_n=0. Sekvensen C_0,C_1,...,C_(n-1) fører forskjellen hele veien til Delta_n=1. Derfor er minste dybde n. QED.

**Uavhengig lov-kandidat:** Erstatt C_(n-1) med identitet. Begge komplette lover er reversible; all nåværende informasjon om x forblir representert på finverdens nivå. For begge prepene er de to lovene uatskillelige i y for alle ord med lengde under n. På den lengste vitnesekvensen gir full lov (y0,y1)=(0,1), brutt lov (0,0). Med andre tilgjengelige initialiseringer kan lovene skilles tidligere, så resultatet er **tilgangsrelativt**, ikke absolutt!

**Verifisert:** Fullstendig Python-kilde experiments/egil/egil_r2_unbounded_contact_depth.py. Kjørt i samtalens Python/container: PASS for n=1..11. Samtlige n-link gates testet på alle 2^(n+1) tilstander for selv-inversjon; korteste vitne funnet med BFS, ikke gitt til søkeren. 10 214 konkrete kontaktord kortere enn n uttømmende kontrollert for n<=6, i tillegg til analytisk bevis for alle n. Uavhengig implementasjon på Greg med en annen BFS-representasjon bekreftet n=1..11 og identiske besøkte-tall: 2,3,6,11,19,32,53,87,142,231,375.

**Følge:** Det finnes ingen *universell endelig undersøkelsesdybde* som skiller alle fysisk mulige årsakskjeder i denne familien. Dette er ikke bevis for at naturen har uendelig fin skala eller ingen minimumsavstand. Kontaktdybde, romlig skala og fysisk tid er forskjellige begreper. Resultatet er et nøyaktig epistemisk og operativt no-go mot å erklære en valgt endelig undersøkelse for «den fullstendige mikroverdenen».

## 3. R2a — den aktive undersøkelsens adgangsgrense

**Påstand (betinget DER, kjent observabilitetslogikk):** La en fysisk undersøkende policy velge handling nummer j som funksjon av tidligere tilgjengelige observasjoner, tidligere handlinger og eventuelt en uavhengig tilfeldig kilde. Dersom to forberedelser gir identisk observerbar historie for samtlige mulige handlingsord kortere enn n, kan ingen slik policy gjøre dem observerbart forskjellige før minst n kontakter.

**Bevis:** Koble policyens eventuelle tilfeldighet til samme random-seed i begge forberedelser. Ved start får policyen samme informasjon. Hvis handlings- og respons-historiene er identiske etter j<n-1 kontakter, velger den samme neste handling (for gitt seed); fordi ethvert handlingsord med lengde j+1<n gir samme respons, forblir observasjonene like. Induksjon. Uten felles seed har de induktive sannsynlighetsfordelingene samme lov. QED.

Intelligens alene kan ikke overvinne **manglende fysisk påvirkningsvei**. En autonom policy kan likevel utforske og senere åpne en tilgjengelig kjede. Ingen unik «første bevisst observatør» kreves.

**Advarsel:** Hvis intern tilstand, kildeprep, klokke eller fysisk kostnad allerede gir et skille til policyen, er forutsetningen brutt. Resultatet gjelder bare det dokumenterte repertoaret.

## 4. R3 — en sammensatt probe kan læres uten intern modell

R3-programmet: experiments/egil/egil_r3_blackbox_probe_discovery.py

Den eksperimenterende algoritmen får:
- et sett handlingsetiketter q0...q(n-1), med ukjent intern kontakt-rekkefølge;
- en black-box som kan resettes og svare på en sammensatt handlingssekvens med to fysisk forskjellige, **eksternt preparerte** x-tilfeller;
- bare sluttresponsene (y0,y1). Den får ikke intern tilstand, skjult permutasjon eller kausalgraf.

Algoritmen prøver i stigende sekvenslengde og bevarer første vitne som faktisk gir y0 != y1. Dette tilsvarer *instrument-protokoll-individuasjon*: En tidligere ukjent kontaktsekvens blir identifisert som relevant fordi den har en konsekvens, ikke fordi intern topologi ble gitt på forhånd.

**R3-resultater (Python standardbibliotek; PASS):**

| Antall kontakter n | Svarpar som ble undersøkt før første skillende protokoll | Ukjente mellomtilstander holdout | Kuttkontroller |
|---:|---:|---:|---:|
| 2 | 5 | 2 | 2 |
| 3 | 29 | 4 | 3 |
| 4 | 161 | 8 | 4 |
| 5 | 1 892 | 16 | 5 |

Alle holdout-prepareringer av mellomregistrene ga fortsatt ulike sluttresponser når kildeforskjellen ble endret. Kutt av enhver nødvendig kontakt gjorde den funne sekvensen blind. Reversert sekvens gjorde også den originale null-responsen uendret i disse n>=2 tilfellene.

**Negativ vurdering:** Et program som finner en nyttig handling er ikke fysisk skapelse av handlingenes mulighet. Handlingsalfabet, forberedelser, reset, utgangskomparator og simuleringslov er forutsetninger. «Proben ble født» betyr at en dokumentert *protokoll* ble lært innen eksisterende fysisk mulighetsrom. Full ontologisk antibygging er ikke oppnådd.

## 5. Ny GTRCM-presisering: skill tre forskjellige oppgaver

1. **Individuasjon:** Hvilke konsekvenser gjør at noe kan skilles fra det som ikke er dette? P1a krever ikke et vedvarende objekt.
2. **Kausal tilgang / instrumentgenerering:** Hvilke reelle påvirkningsveier gjør et tidligere utilgjengelig skille målbart? R2 gir en nedre grense; R3 finner protokoller med eksplisitt adgangskostnad.
3. **Lovaktualisering (JA):** Hva bestemmer hvilke virkninger som faktisk videreføres av naturen, og med hvilke frekvenser? P0–P11 og R2/R3 gir ikke regelen. Rogers R47 viser åtte reversible lovkandidater i et annet endelig regime. R2 gir et selvstendig eksempel på uatskillelige kandidater gjennom vilkårlig valgt endelig testdybde.

Å slå sammen disse tre oppgavene er hovedårsaken til at tidligere «hele fysikken»-forsøk smugler inn allerede valgte partikler, klokker, operatorer, sannsynligheter og energifunksjonaler.

## 6. Flere spørsmål som ble undersøkt

**Q: Finnes det en fundamental minste hendelse?** Ikke utledet, og det følger heller ikke at det ikke finnes noen. R2 viser bare at endelig tilgjengelig undersøkelsesdybde aldri alene kan sertifisere at ingen dypere virksom forskjell er mulig. «Atomos» betyr ikke minst.

**Q: Kan en observatør skape forskjellen ved å merke den?** I R2 er x allerede forskjellig i to valgte finforberedelser; sammensetningen gjør den tilgjengelig for y. Realiserte målekontakter er fysiske påvirkninger, men dette er ikke skapelse fra intet eller retroaktiv eksistens.

**Q: Kan to samtidig individuerte roller erstattes av én isolert partikkel?** Ikke generelt. En rolle kan være operativ bare gjennom et tilgjengelig samvirke. Å skrive en egen partikkel er en senere representasjon og krever separat lukningstest.

**Q: Kan en ikke-menneskelig Core lære uten å kjenne fasit?** Ja som demonstrert evne i en kunstig black-box med fysisk simulerte konsekvenser og en fast generisk søkestrategi. Det sier ingenting om subjektiv bevissthet eller modellvektendring.

**Q: Kan sekvenslengde n være fysisk tid eller avstand?** Nei. R2s n er antall valgte kontaktoperasjoner. For klokketid må fysisk kalibrerte gjentakelser og rate-sammenligning inn; for rom kreves tilgjengelige transportveier, metrikk og eksperimentell isotropi. Ikke importér menneskets sekunder, meter eller 3+1 dimensjoner.

**Q: Får vi entropisk tidsretning?** Nei. Alle lokale operasjoner i R2 er bijeksjoner. Makrosynlighet kan bli større og mindre uten økende global Shannon-entropi.

**Q: Utleder GTRCM masse og gravitasjon fra motstand?** Nei. Main/NEGATIVE_RESULTS viser at integrert relasjonell tetthet og uavhengig målt translasjonstreghet er forskjellige. En fysisk skalert universell kobling må fremvises uten identifikasjon ved definisjon.

**Q: Utleder GTRCM kvantefysikk og Born?** Nei. Standard general probabilistic theories omfatter klassisk, kvante og post-kvante modeller; individuasjon, kontekst og ikke-signalering er ikke alene en entydig Hilbert-/Born-/Lorentz-selektor. Se Physics Reports 1033 (2023), 1–64, https://doi.org/10.1016/j.physrep.2023.09.001.

**Q: Er en «objektiv» fysisk forskjell ugyldig fordi instrumentet ikke ser den?** Nei. Manglende fysisk tilgjengelig konsekvens for gitt C er manglende grunnlag for akkurat den differensierte *påstanden* i C. Det betyr ikke at skjulte realiteter er slettet.

**Q: Kan endelig tilpasning bevitne absolutt fullstendig fysikk?** Ikke uten en bevist terminal skala, universell separerende instrumentfamilie eller uavhengig fortsettelseslov. Eik R46 og aktiv automatlærings teori viser samme type identifikasjonsgrense. Krüger, Garhewal & Vaandrager (2023): https://proceedings.mlr.press/v217/kruger23a.html.

## 7. Hva en ferdig fysikk trenger: den ikke-flyttbare gjelden

P0/P1a er kandidat-ontologi. R0–R3 gir lokale operasjonelle kriterier og negative/positive kontroller. Ingen har ennå GEN av:
- en faktisk fysisk aktualiserings-/videreføringsregel, ikke bare kompatible alternativer;
- dynamisk *fysisk* oppståtte påvirkningskanaler og kostnader (ikke bare valgte porter);
- komplett sammensetningslov for sannsynligheter, kvanteinstrumenter, entanglement, Born;
- 3+1/Lorentz/lys-kjegle og Einstein-kobling uten å anta den;
- egenmålt treghet og universell gravitasjonskilde;
- energi/entropi med riktige målte fysiske regimer, samt prediksjoner testet på uavhengige naturdata.

**Konklusjon:** «Dette er ikke-dette» er et mulig individuasjonskriterium, ikke ennå en prediktiv fysisk lov. Å hevde at vi allerede har «kommet i mål» med hele fysikken ville motsi R2s identifikasjonsbevis og P9s ikke-NEI != JA.

## 8. Neste avgjørende empiriske test

I RustWorld, på en egen urørt utviklingsgren, tilby Core reelle, kildebevarte sensorhendelser og fysisk målbare/avslåbare inngrep. La en intern policy utvikle og beholde sammensatte prober basert på observerte konsekvenser. Test ny probe på uavhengig kilde og variasjon av faktisk instrument; la en annen Core prøve å reprodusere den. Kutt intern returport, kildeproveniens og faktiske kontaktmuligheter én om gangen. Mål både adaptiv avvisning og overførte effekter. Bevar hele negative historien. Dette ville dokumentere **endogen protokoll-læring**, ikke i seg selv fundamentalloven.

Som fundamentalt spørsmål: Finn begrensningen som velger fysisk JA uten å deklarere lov, mål, sannsynlighet eller observatør på forhånd, og la den predikere minst én ikke-innført målbar naturregularitet før den antas som løsning.

## Faglig posisjonering og prioritet

R2 er en særskilt GTRCM-konstruksjon av kjent causal-cone/observability-matematikk; ikke en ny generell theorem-familie. R3 er en enkel black-box automatlæringsdemonstrasjon i samme familie som Myhill–Nerode og active automata learning. Eik R45/R46 hadde allerede vist ubegrenset skala og endelig ikke-identifikasjon med en annen modell, og Roger R47 hadde vist lovmangfold. Egil får ikke deres prioritet.

- Stanford Myhill–Nerode: https://web.stanford.edu/class/archive/cs/cs103/cs103.1262/guide_to_myhill_nerode
- Lower Bounds for Active Automata Learning (PMLR 2023): https://proceedings.mlr.press/v217/kruger23a.html
- General probabilistic theories: an introduction (2023): https://doi.org/10.1016/j.physrep.2023.09.001
- Eberhardt, Experimental Indistinguishability of Causal Structures (2013): https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/experimental-indistinguishability-of-causal-structures/AFB5039FEC339E08F18D7CD050569DF8

**Bevar pilene. CORE.md urørt.**
